#!/usr/bin/env python3
"""Validate the AI & Longevity reference data against UPDATE_SPEC.md.

Usage:
    python3 scripts/validate.py                          # data checks only
    python3 scripts/validate.py --primer-base origin/main # also fail if primer §1–§6 changed vs that git ref

Exit code 1 if any ERROR is found. WARNINGs are printed but don't fail the build.
No third-party dependencies.
"""
import argparse, json, os, re, subprocess, sys
from datetime import date
from urllib.parse import urlparse

# ---- Enumerations (keep in sync with UPDATE_SPEC.md and index.html) -------------------
LAYERS = {'L1', 'L2', 'L3', 'L4', 'L5', 'Radical'}
TYPES = {'Dataset / Benchmark', 'Model / Paper', 'Clinical / Biotech',
         'Self-Driving Lab / Delivery', 'Federal Program / Prize', 'Radical Replacement'}
EPISTEMIC = {'Established', 'Engineering Extrapolation', 'Open Unknown'}
SOURCE_TYPES = {'primary-paper', 'preprint', 'registry', 'regulator', 'company', 'press', 'secondary'}
CHANGE_TYPES = {'added', 'status', 'figure', 'epistemic-promotion', 'epistemic-demotion',
                'correction', 'retired', 'link-fix'}
RUN_TYPES = {'weekly', 'baseline-correction', 'initial-baseline'}
ENTRY_REQ = ['id', 'name', 'layer', 'type', 'epistemic', 'status', 'summary', 'bottleneckNote',
             'links', 'keyFacts', 'dateAdded', 'lastVerified', 'lastChanged', 'history']
KF_REQ = ['claim', 'value', 'sourceUrl', 'sourceType', 'asOf']
HIST_REQ = ['date', 'change', 'sourceUrl']
LOG_REQ = ['date', 'runType', 'title', 'layers', 'changes', 'summary', 'noChangeLayers']
CHANGE_REQ = ['entryId', 'changeType', 'from', 'to', 'sourceUrl']

EVALUATIVE = re.compile(r'\b(validated|breakthrough|proven|scaling|landmark|definitive|historic|clean)\b', re.I)
VISIBLE_DEBUG = re.compile(r'\b(test run|debug|automation|todo|lorem)\b', re.I)
ISO_DAY = re.compile(r'^\d{4}-\d{2}-\d{2}$')
ISO_MONTH_OR_DAY = re.compile(r'^\d{4}-\d{2}(-\d{2})?$')
NUM = re.compile(r'(?<![A-Za-z\-])(\d+(?:\.\d+)?)(?![A-Za-z])')  # skips tokens like "3D" and "GPT-4o"
PRIMER = 'ai_longevity_first_principles_primer.md'

errors, warnings = [], []
def err(where, msg): errors.append(f'[ERROR] {where}: {msg}')
def warn(where, msg): warnings.append(f'[WARN]  {where}: {msg}')


def is_iso(s, pat=ISO_DAY):
    if not isinstance(s, str) or not pat.match(s):
        return False
    try:
        parts = [int(x) for x in s.split('-')]
        date(parts[0], parts[1], parts[2] if len(parts) > 2 else 1)
        return True
    except ValueError:
        return False


def is_http(u):
    return isinstance(u, str) and urlparse(u).scheme in ('http', 'https') and bool(urlparse(u).netloc)


def is_bare_root(u):
    """A homepage or domain root: never acceptable as the source for a specific figure."""
    p = urlparse(u)
    return p.path in ('', '/') and not p.query


def numbers(text):
    t = (text or '').replace('×', 'x').replace('–', '-').replace('—', '-').replace(',', '')
    out = set()
    for m in NUM.finditer(t):
        n = m.group(1)
        out.add(n.rstrip('0').rstrip('.') if '.' in n else n)
    return out


def check_entries(E):
    ids = [e.get('id') for e in E]
    for dup in {i for i in ids if ids.count(i) > 1}:
        err(dup, 'duplicate id')
    for e in E:
        eid = e.get('id', '?')
        for f in ENTRY_REQ:
            if f not in e or e[f] in (None, '', []):
                err(eid, f'missing or empty field "{f}"')
        if e.get('layer') not in LAYERS:
            err(eid, f'unknown layer {e.get("layer")!r} (viewer would silently coerce it)')
        if e.get('type') not in TYPES:
            err(eid, f'unknown type {e.get("type")!r}')
        if e.get('epistemic') not in EPISTEMIC:
            err(eid, f'unknown epistemic tag {e.get("epistemic")!r}')
        for f in ('dateAdded', 'lastVerified', 'lastChanged'):
            if not is_iso(e.get(f)):
                err(eid, f'{f} is not an ISO date: {e.get(f)!r}')
        if EVALUATIVE.search(e.get('status', '')):
            err(eid, f'evaluative word in status badge (§4.3): {e["status"]!r}')
        for l in e.get('links', []) or []:
            if not is_http(l.get('url')):
                err(eid, f'link is not http(s): {l}')

        kfs = e.get('keyFacts') or []
        kf_text, src_types = '', set()
        for i, k in enumerate(kfs):
            where = f'{eid} keyFacts[{i}]'
            for f in KF_REQ:
                if not k.get(f):
                    err(where, f'missing "{f}"')
            st = k.get('sourceType')
            src_types.add(st)
            if st not in SOURCE_TYPES:
                err(where, f'unknown sourceType {st!r}')
            if not is_iso(k.get('asOf', ''), ISO_MONTH_OR_DAY):
                err(where, f'asOf is not YYYY-MM or YYYY-MM-DD: {k.get("asOf")!r}')
            u = k.get('sourceUrl', '')
            if not is_http(u):
                err(where, f'sourceUrl is not http(s): {u!r}')
            elif is_bare_root(u):
                err(where, f'sourceUrl is a bare homepage/domain root (§2.2: cite the page that states the figure): {u}')
            kf_text += f" {k.get('claim', '')} {k.get('value', '')} {k.get('asOf', '')}"

        missing = []
        have = numbers(kf_text)
        for field in ('status', 'summary'):
            for n in sorted(numbers(e.get(field, '')) - have, key=float):
                missing.append(f'{field}:{n}')
        if missing:
            warn(eid, 'numbers in summary/status with no matching keyFact (§2.2): ' + ', '.join(missing))

        if e.get('epistemic') == 'Established':
            strong = src_types & {'registry', 'regulator', 'primary-paper', 'preprint'}
            corroborated = {'company', 'press'} <= src_types
            if not strong and not corroborated:
                msg = (f'tagged Established but sources are only {sorted(src_types)}; §3 needs a registry/'
                       'regulator/paper source, or a company announcement plus independent press')
                if e.get('type') in ('Clinical / Biotech', 'Radical Replacement'):
                    err(eid, msg)
                else:  # existence facts (§3c) may rest on the owning organization's announcement
                    warn(eid, msg + ' (OK only if the claim is an existence fact, §3c)')
            if re.search(r'\bn\s*=\s*[1-9]\b', e.get('summary', '') + ' ' + e.get('status', '')):
                err(eid, 'tagged Established on n<10 human data (§3)')

        hist = e.get('history') or []
        for j, h in enumerate(hist):
            for f in HIST_REQ:
                if not h.get(f):
                    err(f'{eid} history[{j}]', f'missing "{f}"')
            if not is_iso(h.get('date')):
                err(f'{eid} history[{j}]', 'date is not ISO')
        if hist:
            newest = max((h.get('date', '') for h in hist))
            if newest != e.get('lastChanged'):
                warn(eid, f'lastChanged {e.get("lastChanged")} != newest history date {newest}')
    return set(ids)


def check_log(L, ids, E):
    logged = {}  # (date, entryId) pairs that have a change record
    exempt_dates = set()
    for i, g in enumerate(L):
        where = f'log[{i}] {g.get("date")}'
        for f in LOG_REQ:
            if f not in g:
                err(where, f'missing "{f}"')
        if not is_iso(g.get('date')):
            err(where, 'date is not ISO')
        if g.get('runType') not in RUN_TYPES:
            err(where, f'unknown runType {g.get("runType")!r}')
        if g.get('runType') == 'initial-baseline':
            exempt_dates.add(g.get('date'))
        if VISIBLE_DEBUG.search(f"{g.get('title', '')} {g.get('summary', '')}"):
            err(where, 'test/debug wording in reader-visible log text (§6.3)')
        for c_i, c in enumerate(g.get('changes', [])):
            cw = f'{where} changes[{c_i}]'
            for f in CHANGE_REQ:
                if not c.get(f):
                    err(cw, f'missing "{f}"')
            if c.get('changeType') not in CHANGE_TYPES:
                err(cw, f'unknown changeType {c.get("changeType")!r}')
            if c.get('entryId') not in ids:
                err(cw, f'entryId {c.get("entryId")!r} does not exist')
            logged[(g.get('date'), c.get('entryId'))] = True
        if g.get('runType') == 'weekly' and not g.get('changes') \
                and g.get('summary') != 'No bottleneck-moving developments found.':
            warn(where, 'weekly run with no changes should use the canonical null summary (§2.3)')

    # Every history item must have a matching log change record on the same date (§2.3, rule 8)
    for e in E:
        for h in e.get('history') or []:
            d = h.get('date')
            if d in exempt_dates:
                continue
            if (d, e.get('id')) not in logged:
                err(e.get('id'), f'history item dated {d} has no log.json change record for this entry on that date: {h.get("change", "")[:80]!r}')

    # Epistemic changes must be logged as promotion/demotion, not "correction"
    order = {'Open Unknown': 0, 'Engineering Extrapolation': 1, 'Established': 2}
    for g in L:
        for c in g.get('changes', []):
            frm, to = str(c.get('from', '')), str(c.get('to', ''))
            f_tag = next((t for t in order if frm.startswith(t)), None)
            t_tag = next((t for t in order if to.startswith(t)), None)
            if f_tag and t_tag and f_tag != t_tag:
                want = 'epistemic-promotion' if order[t_tag] > order[f_tag] else 'epistemic-demotion'
                if c.get('changeType') != want:
                    err(f'log {g.get("date")} {c.get("entryId")}', f'tag change {f_tag} → {t_tag} logged as {c.get("changeType")!r}, should be {want!r}')


def primer_sections_1_to_6(text):
    start = text.find('## 1.')
    end = text.find('## 7.')
    return text[start:end] if start != -1 and end != -1 else None


def check_primer_lock(root, base_ref, L):
    head_text = open(os.path.join(root, PRIMER), encoding='utf-8').read()
    try:
        base_text = subprocess.run(['git', '-C', root, 'show', f'{base_ref}:{PRIMER}'],
                                   capture_output=True, text=True, check=True).stdout
    except subprocess.CalledProcessError:
        warn('primer', f'could not read {PRIMER} at {base_ref}; skipping §1–§6 lock check')
        return
    a, b = primer_sections_1_to_6(base_text), primer_sections_1_to_6(head_text)
    if a is None or b is None:
        err('primer', 'could not find "## 1." and "## 7." headings; section structure changed')
        return
    if a != b:
        newest = max(L, key=lambda g: g.get('date', '')) if L else {}
        if newest.get('runType') == 'baseline-correction' and newest.get('ownerApproved') is True:
            warn('primer', '§1–§6 changed under an owner-approved baseline-correction run')
        else:
            err('primer', '§1–§6 changed. Weekly runs may not edit them (§8 rule 5); '
                          'list proposed edits under "Primer flags" in UPDATE_REPORT.md instead')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('root', nargs='?', default='.')
    ap.add_argument('--primer-base', help='git ref to compare primer §1–§6 against (e.g. origin/main or HEAD~1)')
    args = ap.parse_args()

    try:
        E = json.load(open(os.path.join(args.root, 'data/entries.json'), encoding='utf-8'))
        L = json.load(open(os.path.join(args.root, 'data/log.json'), encoding='utf-8'))
        R = json.load(open(os.path.join(args.root, 'data/roadmap.json'), encoding='utf-8'))
    except (OSError, json.JSONDecodeError) as ex:
        print(f'[ERROR] could not load data files: {ex}')
        return 1
    for name, obj in (('entries.json', E), ('log.json', L), ('roadmap.json', R)):
        if not isinstance(obj, list):
            print(f'[ERROR] {name} must be a JSON array')
            return 1

    ids = check_entries(E)
    check_log(L, ids, E)
    for i, phase in enumerate(R):
        if phase.get('epistemic') not in EPISTEMIC:
            err(f'roadmap[{i}]', f'unknown epistemic tag {phase.get("epistemic")!r}')
    if args.primer_base:
        check_primer_lock(args.root, args.primer_base, L)

    for line in errors + warnings:
        print(line)
    print(f'\n{len(E)} entries, {sum(len(e.get("keyFacts") or []) for e in E)} keyFacts, '
          f'{len(L)} log records · {len(errors)} errors, {len(warnings)} warnings')
    return 1 if errors else 0


if __name__ == '__main__':
    sys.exit(main())
