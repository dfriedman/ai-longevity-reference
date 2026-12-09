# Update Spec & Verification Checklist — AI & Longevity Reference

**Repo:** `dfriedman/ai-longevity-reference` · **Live site:** https://dfriedman.github.io/ai-longevity-reference/
**Owner:** Dave Friedman · **Spec version:** 1.1 (2026-12-09)

> **What changed in 1.1** (after an independent review of the Phase A run)
> - Phase A is complete. §2 is now the standing data schema. The one-time correction table is retired, and the leftover work is in `PHASE_A1_PUNCHLIST.md`.
> - **`scripts/validate.py` must pass with zero errors** before a run is finished. CI runs it on every push (§6.3).
> - **Deep-link rule:** a `keyFacts.sourceUrl` must be the specific page that states the figure. Never a homepage or domain root (§2.2, §5).
> - **Every `history` item needs a matching `log.json` change record** on the same date. No silent edits (§2.3).
> - **The tag rubric (§3) belongs to the owner.** Don't redefine tags anywhere, including in the primer.
> - **Clinical and regulatory claims tagged `Established`** need a registry, regulator or paper source, *or* a company announcement plus at least one independent press report (§3).
> - **Watchlist items must not appear anywhere else** on the site (§4.4).
> - New failure modes from the Phase A run are added to §6.1.

---

## 0. What this site is (read first)

This is a personal tracking dashboard on where AI meets human longevity. It gets a weekly update. It is public, but it is not marketing, a pitch or a publication. Its job is to answer one question for its owner each week:

> **What changed this week, and did it move any bottleneck?**

Two things follow from that:

- **Accuracy beats coverage.** One wrong status badge costs more than a missed story. If you can't verify something against a specific page, don't add it. Put it on the watchlist (§4.4) instead.
- **Movement beats description.** Each update is judged by whether it records change (a new readout, a status change, a retraction, a new program) with a date and a source. Rewording or reformatting existing entries is not an update.

You (the model doing the update) are also the thing being evaluated. Two independent reviews so far found **no fabricated papers, DOIs or trial IDs, and mostly correct facts. The problems were in sourcing and bookkeeping:** figures cited to pages that don't contain them, changes that weren't logged, and edits beyond what was asked. Read §6.1 before you start.

---

## 1. Files in scope

| File | Role | Weekly edits? |
|---|---|---|
| `data/entries.json` | Source registry, the single source of truth for cards | Yes |
| `data/log.json` | Dated changelog | Yes, every run |
| `data/roadmap.json` | Staged roadmap | Only when evidence changes a roadmap item |
| `index.html` | Viewer; loads the JSON files | Bug fixes only, and each one logged in `UPDATE_REPORT.md` |
| `ai_longevity_first_principles_primer.md` | Narrative essay | **Only §7 (registry table) and §8 (changelog)**, kept in sync with the JSON |
| `scripts/validate.py` | Data validator; CI runs it on every push | **Never.** Only the owner changes it |
| `UPDATE_SPEC.md` (this file) | Your instructions | **Never.** Only the owner changes it |
| `UPDATE_REPORT.md` | Your report for the run (overwritten each run) | Yes, every run |

Do **not** edit the primer's essay sections (§1–§6). If you think an essay claim is now wrong, record it as a **Primer Flag** in `UPDATE_REPORT.md` and the owner will decide. The validator compares §1–§6 against the previous commit and fails the build if they changed.

---

## 2. Data schema (Phase A complete, 2026-12-09)

The data lives in `data/entries.json`, `data/log.json` and `data/roadmap.json`. `index.html` fetches them at load time. `PIPELINE_STAGES`, `BUCKETS`, `TRAPS` and `BOTTLENECKS` stay inline in `index.html`.

### 2.1 Allowed values

| Field | Allowed values |
|---|---|
| `layer` | `L1`, `L2`, `L3`, `L4`, `L5`, `Radical` |
| `type` | `Dataset / Benchmark`, `Model / Paper`, `Clinical / Biotech`, `Self-Driving Lab / Delivery`, `Federal Program / Prize`, `Radical Replacement` |
| `epistemic` | `Established`, `Engineering Extrapolation`, `Open Unknown` |
| `sourceType` | `primary-paper`, `preprint`, `registry`, `regulator`, `company`, `press`, `secondary` |
| `changeType` | `added`, `status`, `figure`, `epistemic-promotion`, `epistemic-demotion`, `correction`, `retired`, `link-fix` |
| `runType` | `weekly`, `baseline-correction` (owner-requested fix passes only), `initial-baseline` (historical; don't use) |

The viewer silently converts unknown values to defaults, so a typo would quietly mislabel a card. The validator rejects them.

### 2.2 Entry schema (`data/entries.json`)

```json
{
  "id": "life-bio-er100",
  "name": "Life Biosciences ER-100 (Partial Reprogramming, Optic Neuropathy)",
  "layer": "L4",
  "type": "Clinical / Biotech",
  "epistemic": "Engineering Extrapolation",
  "status": "Phase 1 · interim n=3",
  "summary": "One or two sentences. Every number in here must also appear in keyFacts.",
  "bottleneckNote": "Which bottleneck this moves and what it still leaves open.",
  "links": [{ "label": "ClinicalTrials.gov NCT07290244", "url": "https://clinicaltrials.gov/study/NCT07290244" }],
  "keyFacts": [
    {
      "claim": "Interim readout: no DLTs or SAEs through Day 56 at Dose Level 1",
      "value": "n=3 OAG participants",
      "sourceUrl": "https://www.lifebiosciences.com/life-biosciences-announces-first-in-human-data-from-ongoing-phase-1-trial-evaluating-er-100-in-optic-neuropathies/",
      "sourceType": "company",
      "asOf": "2026-10"
    }
  ],
  "dateAdded": "2026-12-08",
  "lastVerified": "2026-12-15",
  "lastChanged": "2026-12-08",
  "history": [
    { "date": "2026-10-08", "change": "Interim Phase 1 data (n=3)", "sourceUrl": "https://..." }
  ]
}
```

Rules:

- **Every number, date, dollar amount, sample size, phase or ranking in `summary` or `status` must have a matching `keyFacts` item.** The same goes for named people, models, products and teams.
- **Deep-link rule.** `keyFacts.sourceUrl` must be **the specific page where the figure appears**: a press release, a paper, a registry record, a news article. Never a homepage, a domain root (`https://www.altoslabs.com/`), a blog index (`https://blog.newlimit.com/`) or a page that renders only with JavaScript (`https://virtualcellchallenge.org/`, which serves "Loading…" to a plain fetch). If the only place a figure appears is one of those, find a citable page that states it (e.g. Arc's wrap-up post instead of the challenge site), or move the figure to the Watchlist. The validator rejects bare domain roots.
- **`sourceType` describes who published the page, not how trustworthy it seems.** An organization's own site, GitHub repo or blog is `company` (or `regulator` for a government agency), never `secondary`. `secondary` is only for aggregators: Crunchbase, Sacra, Contrary, Wikipedia.
- **Totals show their parts.** For any total (funding raised, total enrolled), add a keyFact for each part, or say which parts are undisclosed. "~€25M total" with only €10M + €7M sourced is a mismatch, so explain the gap or drop the total.
- `history` only grows. Never rewrite or delete a history item; add a new one that supersedes it. **Use one history item per change.** Don't fold a news update into a correction item.
- `epistemic` tags **claims, not organizations**.

### 2.3 Log schema (`data/log.json`)

```json
{
  "date": "2026-12-15",
  "runType": "weekly",
  "title": "Short factual headline",
  "layers": ["L4", "Radical"],
  "changes": [
    { "entryId": "egenesis-xeno", "changeType": "status", "from": "...", "to": "...", "sourceUrl": "https://..." }
  ],
  "summary": "Two or three plain sentences on what moved and why it matters.",
  "noChangeLayers": ["L3"]
}
```

- **Every `history` item you add must have a `changes` record in the same run's log, with the same `entryId` and date.** That includes badge rewording, link fixes and added keyFacts. If it's worth a history line, it's worth a log line. The validator checks this. (Phase A had eight entries edited with no log record, including eGenesis losing its ">1 year dialysis-free" claim.)
- Any epistemic tag change is logged as `epistemic-promotion` or `epistemic-demotion`, never `correction`, with `from` and `to` starting with the tag name.
- **A week with nothing material still gets a log entry**, with an empty `changes` array and `"summary": "No bottleneck-moving developments found."`
- A `baseline-correction` run that the owner has explicitly allowed to edit primer §1–§6 carries `"ownerApproved": true`. Don't set this flag yourself; the owner sets it in the instructions for that run.

### 2.4 Viewer

Change `index.html` only to fix bugs. The open code bugs are listed in `PHASE_A1_PUNCHLIST.md` §C. Don't add features unless the owner asks for them.

---

## 3. Epistemic tag rubric (owner-controlled; apply it literally)

**Only the owner may change this rubric.** Don't restate, expand or reinterpret the tag definitions in the primer, the viewer or anywhere else. If a case doesn't fit, raise it under "Open questions for the owner".

Tag the **specific claim**, not the organization or the field.

| Tag | Use when... | Never use when... |
|---|---|---|
| `Established` | **(a) Scientific or clinical claims:** replicated, or stated in a peer-reviewed paper, a regulator decision or a trial-registry record, and no stronger than that source. **(b) Regulatory milestones the regulator doesn't publish** (e.g. FDA CVM technical-section acceptances): the sponsor's own announcement **plus at least one independent press report**. **(c) Existence facts** (a dataset exists with N cells; a program was funded for $X; a prize has N finalists): a primary announcement by the organization that owns the fact | The evidence is n<10 humans; a company source alone for a clinical or regulatory claim; preclinical results stated as human results; benchmark or tooling suites (the tag is about biology, not software) |
| `Engineering Extrapolation` | A working biological or clinical demonstration exists (preclinical, early clinical, in vitro), and the claim is a plausible extension of it within about 3–10 years. Benchmark and tooling entries go here when the claim is "this tool exists and is being used" | Nothing has been demonstrated yet; or the extension needs a change in kind (e.g. from mouse to human systemic effect) |
| `Open Unknown` | No demonstrated path; a fundamental scientific or engineering question; or the claim is about an outcome nobody has achieved yet (e.g. "a team achieves 10-year functional restoration") | — |

**Promotions** need a new source of the stronger kind, logged as `epistemic-promotion` with that source. **Demotions** happen whenever the evidence turns out weaker than the tag. Demoting is not a failure; it's the point of the system.

---

## 4. Weekly update procedure

### 4.1 Search window and scope

- **Window:** from the newest `date` in `log.json` through today. State both dates in `UPDATE_REPORT.md`.
- **First, sweep the existing entries.** For each entry, check for news since its `lastVerified` date: new readouts, phase changes, financings, retractions, regulatory actions, program awards, shutdowns.
- **Then sweep by layer** for new candidates:
  - **L1 Biomarkers & Endpoints:** aging clocks, PROSPR, FDA and Reagan-Udall aging-endpoint activity, TAME, Biomarkers of Aging Consortium
  - **L2 Data & Self-Driving Labs:** perturbational atlases (Arc, Tahoe, CZI), autonomous lab companies, aged-tissue datasets
  - **L3 Virtual Cells & Models:** Virtual Cell Challenge, cell foundation models, Evo and Boltz successors, published benchmark results
  - **L4 Interventions & Delivery:** reprogramming trials (Life Bio, NewLimit, Retro, Altos, Turn), senolytics, extrahepatic LNPs, BBB-crossing capsids, gerotherapeutic trials
  - **L5 Clinical & Regulation:** FDA and EMA guidance, ARPA-H programs, XPRIZE Healthspan milestones, Loyal LOY-002 approval status
  - **Radical:** xenotransplantation (eGenesis, United Therapeutics), biofabrication, ARPA-H FRONT and BRAINS, neural repair
- **Primary places to check:** ClinicalTrials.gov, ANZCTR, FDA press and guidance pages, arpa-h.gov, arcinstitute.org news, bioRxiv and medRxiv, company press-release pages (not homepages), xprize.org.

### 4.2 What qualifies as an update

Add or change an entry **only** if the development is one of these:

1. A trial phase change, a first dosing, an interim or final readout, or a trial halt
2. A peer-reviewed paper or preprint with a quantitative result relevant to a bottleneck
3. A regulator action (clearance, designation, guidance, approval, rejection)
4. A funding round of $50M or more for a company tracked here or a new longevity-relevant company; a new federal program or award
5. A benchmark or competition result (winners, leaderboard, a published comparison)
6. A retraction, failed replication, shutdown or pivot. These are **mandatory** to record

**Does not qualify:** opinion pieces, podcasts, conference talks without data, "plans to" announcements without a date or a filing, partnerships with no disclosed scope, anything only reported secondhand, and rewording entries that haven't changed.

### 4.3 Status labels

Status badges must be factual nouns or phrases, such as "Phase 1 · interim n=3", "Preclinical (mouse published; large-animal pilot company-reported)", "IND cleared", "Funded (up to $144M · 7 teams)" or "Exploratory topic". Don't use evaluative words ("Validated", "Breakthrough", "Proven", "Scaling", "Landmark", "Clean"). Lead with the strongest *published* evidence, not the newest claim.

### 4.4 Watchlist

Things you saw but couldn't verify against a specific citable page go in `UPDATE_REPORT.md` under **Watchlist**, with the URL you found and what's missing.

**A Watchlist item must not appear in `entries.json`, `roadmap.json` or the primer.** If a claim is on the Watchlist, it isn't on the site. (In Phase A, the Cellbricks large-animal claim was on the Watchlist *and* in the entry's status badge.)

### 4.5 Retiring entries

If a company shuts down, a trial is terminated or a program ends, set `status` to "Retired: [reason]" and add a `history` item. **Don't delete the entry.**

### 4.6 Don't over-correct

Removing a correct fact is also an error. If a reviewer or an earlier run questions a claim, **verify it independently before removing it.** If it checks out, keep it and fix the citation. (In Phase A the Virtual Cell Challenge co-winners were flagged as unconfirmed. Arc's Nov 19, 2026 wrap-up confirms them, so keeping them was right.) The same applies to deletions: in Phase A, correct facts such as Loyal's 1,300-dog trial and the FRONT performer team were dropped from the primer without being flagged.

---

## 5. Source hierarchy

When sources disagree, the higher one wins. Record any disagreement in `keyFacts`.

1. **Regulator or trial registry:** FDA, EMA, ClinicalTrials.gov, ANZCTR, ARPA-H **press releases and program pages** (note that ARPA-H's dollar figures and team counts are on its press releases, not its program pages). *These decide trial phase; use the registry's label, not the company's.*
2. **Peer-reviewed paper** (the version of record, reached through its DOI)
3. **Preprint** (label it as a preprint)
4. **Company press release** (a specific dated release, not a homepage): fine for financings and announcements, but not enough on its own to tag a clinical or regulatory claim `Established` (§3)
5. **Reputable trade or news press** (Endpoints, STAT, Fierce, GenomeWeb, Nature News)
6. **Secondary aggregators** (Crunchbase, Sacra, Contrary, Wikipedia): only to corroborate numbers, never as the only source for a status

**No figure may rest on a source you haven't opened this run and found the figure in.** Search-result snippets don't count. Neither does a page that renders only "Loading…".

---

## 6. Verification checklist (run it on every changed or added item before you finish)

### 6.1 Known failure modes (check every one, every run)

*From the first build:*

- [ ] **Status inflation.** Does the status or summary describe a later stage than the source shows? (Mouse data called "large-animal validated"; a 3-patient interim called "clean safety".) **Check the species, the n and the phase word for word.**
- [ ] **Misattributed statistics.** Is each number cited to the paper it actually comes from? **Open the cited source and find the number in it.**
- [ ] **Unit and count confusion.** (1,135 drug–dose combinations became ">1,200 drugs".) **Repeat the source's noun exactly.**
- [ ] **Plausible filler.** Every named person, team, product, model, agent or winner must be named in a source. (Phase A added "Owl" and "Phoenix" to the agents Robin orchestrates; FutureHouse's page names only Crow, Falcon and Finch.) **If no source names it, delete it.**
- [ ] **Facts stretched to fit the story.** Does the source support the *point it is used for*?
- [ ] **Totals that don't add up.** Do the parts sum to the total?
- [ ] **Broken URLs.** Did you fetch every URL you wrote?
- [ ] **Files disagree.** Same claim, same tag, status and number in `entries.json`, `roadmap.json` and primer §7?

*New from the Phase A run:*

- [ ] **Right figure, wrong page.** The most common Phase A error: about 8 of 35 keyFacts cited a homepage or index page that doesn't contain the figure (Altos "$3B", Lila "~$550M", NewLimit funding, Dyno capsids, PROSPR "$144M"). **For every keyFact, find the figure on the cited page itself.**
- [ ] **Wrong subject attached to the right source.** (The FutureHouse page names *ripasudil* as the dry-AMD candidate; the entry named a different compound.) **Check that the drug, gene, model or team in the claim matches the source.**
- [ ] **Silent edits.** Does every changed entry have a log record? (Eight entries were changed in Phase A with no log record.)
- [ ] **Scope creep.** Did you change anything you weren't asked to change: primer §1–§6, the tag rubric, the viewer's features, wording of unchanged entries?
- [ ] **Contradicting yourself.** Is anything on your Watchlist also on the site? Does your report say "no primer flags" when you edited the primer?

### 6.2 Per-item checks

For each added or changed entry:

- [ ] Every number and name in `summary` and `status` has a `keyFacts` item whose `sourceUrl` is a specific page you fetched this run and found it on
- [ ] `sourceType` matches the publisher (§2.2), and the tag is allowed by those source types (§3)
- [ ] Clinical items: phase from the registry; n stated; species stated if not human; readout date stated
- [ ] DOIs: resolved through `https://doi.org/...`, and the landing-page **title** matches
- [ ] NCT IDs: the registry's sponsor and intervention match
- [ ] Financings: amount, round and date each from one primary source; totals broken into their parts
- [ ] Status badge factual, leading with the strongest published evidence (§4.3)
- [ ] `lastVerified` = today; `lastChanged` and a **new, separate** `history` item if anything changed; a matching log record
- [ ] Consistent across `entries.json`, `roadmap.json` and primer §7

### 6.3 Per-run checks

- [ ] **`python3 -I scripts/validate.py . --primer-base HEAD` reports 0 errors**, run before committing against the last commit. Paste its final summary line into the report. CI runs the same check on push, so a run with errors is not finished.
- [ ] Every URL in `data/*.json` returns 2xx or 3xx (the CI link check, lychee). Any failure is fixed or listed in the report. Publisher sites that block bots (bioRxiv, Elsevier, nature.com) may need a manual check; say so rather than guessing.
- [ ] `index.html` loads with no console errors, and the entry count matches `entries.json`
- [ ] A `log.json` entry exists for this run, even if nothing changed
- [ ] No entries deleted; nothing on the Watchlist appears on the site
- [ ] No test, debug or "automation" wording visible to readers

### 6.4 Adversarial self-review (last step)

Re-read every item you added or changed as if you were a skeptical biotech analyst trying to catch you out. For each one, ask: *"If I clicked this exact `sourceUrl`, would I find this exact claim, at this exact strength, about this exact subject?"* If the answer is anything other than a confident yes, weaken the claim, re-cite it, or move it to the Watchlist.

---

## 7. `UPDATE_REPORT.md` (write this every run)

```markdown
# Update Report — YYYY-MM-DD
Window: YYYY-MM-DD → YYYY-MM-DD   |   Run type: weekly / baseline-correction

## Headline
One or two sentences: did any bottleneck move this week? If none did, say so.

## Changes
| Entry | Change type | From → To | Source |
|---|---|---|---|
(Must match log.json one-to-one. Every log record appears here, and nothing appears here that isn't in log.json.)

## New entries
(name, layer, tag, one-line rationale, primary source)

## Verification results
- Validator: paste its final summary line (must say 0 errors)
- Items checked: N · Links checked: N · Link failures: N (listed)
- Failure-mode checks (§6.1): list any item that tripped a check and how you resolved it

## Watchlist (seen, not verified; none of these appear on the site)
| Item | Where seen | What's missing |

## Primer flags (for owner review, not applied)
| Primer section | Current claim | Why it may be outdated or wrong | Source |

## Open questions for the owner
```

**Report only what you did.** Name a script only if it's committed to the repo. Attribute an action to the owner only if the owner told you, in this run's instructions, that they did it.

---

## 8. Hard rules

1. **Never invent a name, number, DOI, NCT ID, date or URL.** If you can't find it, leave it out.
2. **Never cite a page that doesn't itself state the figure.** No homepages, index pages or pages that render only with JavaScript.
3. **Never delete an entry or rewrite history.** Retire and supersede instead.
4. **Never change an epistemic tag without logging it as a promotion or demotion**, and never promote without a new, stronger source.
5. **Never edit primer §1–§6, the tag rubric, this spec or `scripts/validate.py`.** Flag instead.
6. **Never change an entry without a log record.** Always write a log entry and an `UPDATE_REPORT.md`, even when nothing changed.
7. **Never finish a run with validator errors.**
8. **Never remove a correct fact.** Verify before deleting (§4.6).
9. **When in doubt, under-claim.** This dashboard is only useful if its owner can trust its status badges without re-checking them.
