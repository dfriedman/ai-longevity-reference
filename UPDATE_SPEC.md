# Update Spec & Verification Checklist — AI & Longevity Reference

**Repo:** `dfriedman/ai-longevity-reference` · **Live site:** https://dfriedman.github.io/ai-longevity-reference/
**Owner:** Dave Friedman · **Spec version:** 1.0 (2026-12-09)

---

## 0. What this site is (read first)

This is a personal tracking dashboard on where AI meets human longevity. It gets a weekly update. It is public, but it is not marketing, a pitch or a publication. Its job is to answer one question for its owner each week:

> **What changed this week, and did it move any bottleneck?**

Two things follow from that:

- **Accuracy beats coverage.** One wrong status badge costs more than a missed story. If you can't verify something against a primary source, don't add it. Put it on the watchlist (§4.4) instead.
- **Movement beats description.** Each update is judged by whether it records change (a new readout, a status change, a retraction, a new program) with a date and a source. Rewording or reformatting existing entries is not an update.

You (the model doing the update) are also the thing being evaluated. An independent review of the first version found **no fabricated papers, DOIs or trial IDs, but a consistent set of subtler errors.** They are listed in §6.1 and the verification checklist targets them directly. Read that section before you start.

---

## 1. Files in scope

| File | Role | Weekly edits? |
|---|---|---|
| `data/entries.json` | Source registry, the single source of truth for cards | Yes |
| `data/log.json` | Dated changelog | Yes, every run |
| `data/roadmap.json` | Staged roadmap | Only when evidence changes a roadmap item |
| `index.html` | Viewer; loads the JSON files | Only in Phase A (one-time) or for bug fixes |
| `ai_longevity_first_principles_primer.md` | Narrative essay | Only §7 (registry table) and §8 (changelog), kept in sync with the JSON |
| `UPDATE_REPORT.md` | Your report for the run (overwritten each run) | Yes, every run |

Do **not** rewrite the primer's essay sections (§1–§6) during weekly runs. If you think an essay claim is now wrong, record it as a **Primer Flag** in `UPDATE_REPORT.md` and the owner will decide.

---

## 2. Phase A: one-time restructure and corrections (do this before the first weekly run)

### 2.1 Move the data out of the HTML

Move `BASELINE_ENTRIES`, `BASELINE_LOGS` and `ROADMAP` out of `index.html` into `data/entries.json`, `data/log.json` and `data/roadmap.json`. `index.html` should `fetch()` them at load time.

- GitHub Pages serves these files directly, so no build step is needed.
- Keep `PIPELINE_STAGES`, `BUCKETS`, `TRAPS` and `BOTTLENECKS` inline. They are conceptual framing, not tracked data.
- Replace the hardcoded "Last Updated: Dec 8, 2026" with the newest `date` in `log.json`.
- Replace the hardcoded `0` counts in the HTML with `–` placeholders. Crawlers and link unfurlers don't run JS, and "0 entries" looks broken to them.

### 2.2 Entry schema (`data/entries.json`)

Keep the existing field names so the viewer's code changes stay small, and add the fields marked **new**:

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
      "sourceUrl": "https://www.lifebiosciences.com/...",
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

- **Every number, date, dollar amount, sample size, phase or ranking in `summary` or `status` must have a matching `keyFacts` item with a `sourceUrl`.** Nothing without a source.
- `sourceType` is one of `primary-paper`, `preprint`, `registry` (ClinicalTrials.gov, ANZCTR, etc.), `regulator` (FDA, EMA, ARPA-H), `company`, `press` or `secondary`. See the hierarchy in §5.
- `history` only ever grows. Never rewrite or delete history items; add a new one that supersedes the old.
- `epistemic` tags **claims, not organizations**. If an entry is about a company, the tag applies to the specific claim in `summary`, not the company's prospects.

### 2.3 Log schema (`data/log.json`)

```json
{
  "date": "2026-12-15",
  "runType": "weekly",
  "title": "Short factual headline",
  "layers": ["L4", "Radical"],
  "changes": [
    { "entryId": "egenesis", "changeType": "status", "from": "...", "to": "...", "sourceUrl": "https://..." }
  ],
  "summary": "Two or three plain sentences on what moved and why it matters.",
  "noChangeLayers": ["L3"]
}
```

`changeType` is one of `added`, `status`, `figure`, `epistemic-promotion`, `epistemic-demotion`, `correction`, `retired` or `link-fix`.

**A week with nothing material still gets a log entry**, with an empty `changes` array and `"summary": "No bottleneck-moving developments found."` A null result is data.

### 2.4 Required corrections from the independent review

Make each fix, log it as `changeType: "correction"` in a single `runType: "baseline-correction"` log entry, and update the primer's §7 table and any essay sentence that repeats the same claim (this is the one time you may edit primer §1–§6).

| # | Item | Problem | Fix |
|---|---|---|---|
| 1 | Log entry "Automation Test Run Verified (Dec 2026 Enrichments)" | A test artifact that is visible to readers | Delete it. Keep its substantive content only if it survives the corrections below |
| 2 | Cellbricks (`status: "Large-Animal Validated"`; primer §4.2 tagged `[Established]`) | The only published in-vivo result is **mice** (vascularized adipose implants, ~7 weeks). The March 2026 €10M raise funds *planned* animal studies. "Autologous" and "full core vascular integration in large animals" have no source | Status → "Preclinical (mouse)". Epistemic → `Engineering Extrapolation` in both files. Remove the large-animal claim, and remove "soft-tissue printing in large animals" from the roadmap unless you find a primary source |
| 3 | Wyss-Coray organ clocks: "~20% of adults have accelerated aging in ≥1 organ" | The figure is real but comes from **Oh et al., *Nature* 2023** (doi:10.1038/s41586-023-06802-1), not the linked *Nat Med* 2025 paper | Either re-cite to the 2023 paper, or restate using the 2025 paper's findings (n=44,498, 11 organs; about one-third had ≥1 organ with *extreme* age, aged or youthful; aged brain HR ≈3.1 for Alzheimer's) |
| 4 | Tahoe-100M ">1,200 drugs" | The preprint reports **379 distinct drugs** and **1,135 drug–dose combinations** across 50 cancer cell lines | "379 drugs (≈1,100 drug–dose conditions)" |
| 5 | 2026 Virtual Cell Challenge co-winners "FlowState" and Xaira "X-Team" | No source found. Only **Illumina BioInsight AI Lab's CellularAI (1st place)** is confirmed | Check Arc's official 2026 results page. Keep only winners named there; otherwise list CellularAI alone |
| 6 | NewLimit ">$750M total" | Disclosed rounds add up to about $650M (Crunchbase ≈$682M) | "≈$650M+ raised; $435M Series C (Jun 2026)" |
| 7 | Lila Sciences "+ $100M AWS" | The $100M is **Amazon's own** Discovery Labs program (announced Dec 1, 2026). It is **materials-focused** (cooling, fuels, packaging, quantum materials), and Amazon keeps the IP | Status → "~$550M raised". Describe the Amazon deal as a materials-discovery partnership, and don't use it as evidence for biology or longevity self-driving labs. "Lila Iris" is real; keep it |
| 8 | ER-100 "Phase 1/2A … clean safety" | The registry lists **Phase 1** (the company's pipeline page says 1/2A). Interim data is **n=3** at Dose Level 1 through Day 56, with visual-field improvement in 2 of 3 | Status → "Phase 1 · interim n=3". Always state n |
| 9 | OpenAI GPT-4b micro link (two uses) | `openai.com/index/accelerating-life-sciences-research` returns 404 | `https://openai.com/index/accelerating-life-sciences-research-with-retro-biosciences`. Also note it's ">50× reprogramming-marker *expression*", not "50× more potent" |
| 10 | FutureHouse "agents (Robin, Falcon, Finch)" | Robin is the multi-agent *system* that runs Crow, Falcon and Finch | Fix the wording. Note that humans did the wet-lab work in the dry-AMD result |
| 11 | ARPA-H BRAINS "Active Federal Initiative" | Exploratory topic with submissions under review; no awards yet (as of Dec 2026) | Status → "Exploratory topic (no awards yet)" |
| 12 | XPRIZE Healthspan "ages 50–90" | XPRIZE's own pages disagree (50–80 on the prize page, 50–90 in the Aug 2026 finalist news) | Use the prize page's range and note the discrepancy in `keyFacts` |
| 13 | AAV capsids "ML-designed … evading neutralizing antibodies" | Apertura's hTfR1 capsid isn't described as ML-designed, and antibody evasion isn't claimed | Remove "evading neutralizing antibodies". Credit ML design only where the source does (e.g. Dyno) |
| 14 | Retro "$1.8B-valued" | Make sure $1.8B is a **pre-money valuation** (retro.bio fundraising post), not a raise | Confirm against retro.bio, then cite it |
| 15 | Roadmap: "routine clinical pig-kidney xenotransplants" by 2030 | EXPAND is Phase 1/2/3 and EXTEND dosed its first patient Nov 2026 | Change to "first regulatory approval decisions for xenokidneys" |
| 16 | Roadmap: "Plausible 5–15 year extensions in healthy active lifespan" | No intervention has shown human healthspan extension; there's no base rate. The HTML drops the primer's `Open Unknown` hedge | Tag `Open Unknown` in both files, or remove the number |
| 17 | Unsourced figures in primer §5 synthesis matrix and Trap 4: "15+ yrs → 2–4 yrs", ">90% of candidates eliminated", "10× harder", "cut trial size 2–5×" | No source, no tag | Source each one or turn it into qualitative wording |
| 18 | Benchmarks tagged `Established` (cz-benchmarks, ComputAgeBench) | The tag means "replicated in human/clinical data". A benchmark suite can't meet that | Re-tag against the rubric in §3 |
| 19 | Two Cell 2026 DOIs (`10.1016/j.cell.2026.08.035`, `…08.004`) | They resolve to real Cell articles, but the titles weren't confirmed | Fetch the landing pages and confirm the titles match |

### 2.5 Viewer fixes in Phase A (keep them small)

- **Sanitize on import and on load:** keep only plain objects, coerce fields to strings, force `links` to an array, keep URLs only if `new URL(u).protocol` is `http:` or `https:`, and save to localStorage only after validation succeeds. Wrap each tab's render call in its own `try/catch`. Add a "Clear local data" button.
- **Search:** include link labels and URLs in the search text, so trial IDs like `NCT07290244` match.
- **Head tags:** add Open Graph and Twitter card tags (`og:title`, `og:description`, `og:url`, `og:image` at 1200×630, `twitter:card=summary_large_image`), plus a favicon (an inline SVG data URI is fine).
- **"What changed" view:** add one. It shows `log.json` entries newest-first and lists each change as a link to its card. It can live in the Research Log tab.
- **Accessibility:** add `for=` to every form label, `role="tab"` and `aria-selected` to the tabs, `role="dialog"` to the modals, and close modals on Escape.

---

## 3. Epistemic tag rubric (apply it literally)

Tag the **specific claim**, not the organization or the field.

| Tag | Use when... | Never use when... |
|---|---|---|
| `Established` | The claim is replicated, or appears in a peer-reviewed paper, a regulator decision or a trial-registry result, **and** the claim is no stronger than that source. Also for existence facts (a dataset exists with N cells; a program was funded for $X) | The evidence is n<10 humans; a single company press release; preclinical results stated as human results; a benchmark suite (the tag is about biology, not tooling) |
| `Engineering Extrapolation` | A working demonstration exists (preclinical, early clinical, in vitro), and the claim is a plausible extension of it within about 3–10 years | Nothing has been demonstrated yet; or the extension needs a change in kind (e.g. from mouse to human systemic effect) |
| `Open Unknown` | No demonstrated path; a fundamental scientific or engineering question | — |

**Promotions** (e.g. Extrapolation → Established) need a new source of the stronger kind (§5), logged as `epistemic-promotion` with that source. **Demotions** happen whenever the evidence for the current tag turns out to be weaker than thought. Demoting is not a failure; it's the point of the system.

---

## 4. Weekly update procedure

### 4.1 Search window and scope

- **Window:** from the newest `date` in `log.json` through today. State both dates in `UPDATE_REPORT.md`.
- **First, sweep the existing entries.** For each of the ~24 entries, check for news since its `lastVerified` date: new readouts, phase changes, financings, retractions, regulatory actions, program awards, shutdowns.
- **Then sweep by layer** to find new candidates:
  - **L1 Biomarkers & Endpoints:** aging clocks, PROSPR, FDA/Reagan-Udall aging-endpoint activity, TAME, Biomarkers of Aging Consortium
  - **L2 Data & Self-Driving Labs:** perturbational atlases (Arc, Tahoe, CZI), autonomous lab companies, aged-tissue datasets
  - **L3 Virtual Cells & Models:** Virtual Cell Challenge, cell foundation models, Evo/Boltz successors, published benchmark results
  - **L4 Interventions & Delivery:** reprogramming trials (Life Bio, NewLimit, Retro, Altos, Turn), senolytics, extrahepatic LNPs, BBB-crossing capsids, gerotherapeutic trials
  - **L5 Clinical & Regulation:** FDA and EMA guidance, ARPA-H programs, XPRIZE Healthspan milestones, Loyal LOY-002 approval status
  - **Radical:** xenotransplantation (eGenesis, United Therapeutics), biofabrication, ARPA-H FRONT/BRAINS, neural repair
- **Primary places to check:** ClinicalTrials.gov, FDA press and guidance pages, arpa-h.gov, arcinstitute.org, bioRxiv and medRxiv, company newsrooms, xprize.org.

### 4.2 What qualifies as an update

Add or change an entry **only** if the development is one of these:

1. A trial phase change, a first dosing, an interim or final readout, or a trial halt
2. A peer-reviewed paper or preprint with a quantitative result relevant to a bottleneck
3. A regulator action (clearance, designation, guidance, approval, rejection)
4. A funding round of $50M or more for a company tracked here or a new longevity-relevant company; a new federal program or award
5. A benchmark or competition result (winners, leaderboard, a published comparison)
6. A retraction, failed replication, shutdown or pivot. These are **mandatory** to record

**Does not qualify:** opinion pieces, podcasts, conference talks without data, "plans to" announcements without a date or a filing, partnerships with no disclosed scope, or anything only reported secondhand.

### 4.3 Status labels

Status badges must be factual nouns or phrases, such as "Phase 1 · interim n=3", "Preclinical (mouse)", "IND cleared", "Funded ($144M · 7 teams)" or "Exploratory topic". Don't use evaluative words like "Validated", "Breakthrough", "Proven" or "Scaling" unless they are quoted from a regulator.

### 4.4 Watchlist

Things you saw but couldn't verify against a primary source go in `UPDATE_REPORT.md` under **Watchlist**, with the URL you found and what's missing. Don't put them in `entries.json`.

### 4.5 Retiring entries

If a company shuts down, a trial is terminated or a program ends, set `status` to "Retired: [reason]" and add a `history` item. **Don't delete the entry.**

---

## 5. Source hierarchy

When sources disagree, the higher one wins. Record any disagreement in `keyFacts`.

1. **Regulator or trial registry:** FDA, EMA, ClinicalTrials.gov, ANZCTR, ARPA-H program pages. *These decide trial phase. Company pipeline pages sometimes label a trial differently (e.g. "1/2A" against a registry "Phase 1"); use the registry's label.*
2. **Peer-reviewed paper** (the version of record, reached through its DOI)
3. **Preprint** (label it as a preprint)
4. **Company press release or newsroom:** fine for financings and announcements, but not enough on its own to tag a clinical result `Established`
5. **Reputable trade or news press** (Endpoints, STAT, Fierce, GenomeWeb, Nature News)
6. **Secondary aggregators** (Crunchbase, Sacra, Contrary, Wikipedia): only to corroborate numbers, never as the only source for a status

**No source may be the only support for a figure unless you have opened that source's page and found the figure there.** Search-result snippets don't count.

---

## 6. Verification checklist (run it on every changed or added item before you finish)

### 6.1 Known failure modes, from the independent review of the first build

These are the errors the first build actually made. Check for every one of them, every run.

- [ ] **Status inflation.** Does the status or summary describe a later stage than the source shows? (First build: mouse data was described as "large-animal validated"; a three-patient interim readout as "clean safety"; an exploratory topic as an "active initiative".) **Check the species, the n and the phase word for word against the source.**
- [ ] **Misattributed statistics.** Is each number cited to the paper it actually comes from? (First build: a 2023 *Nature* figure was cited to a 2025 *Nat Med* paper by the same group.) **Open the cited source and find the number in it.**
- [ ] **Unit and count confusion.** Is the number counting the right thing? (First build: 1,135 drug–dose combinations became ">1,200 drugs"; "50× marker expression" became "50× more potent".) **Repeat the noun that goes with the number exactly as the source has it.**
- [ ] **Plausible filler at the edge of knowledge.** For every named person, team, product, model or winner: is there a source that names it? (First build: two unconfirmed Virtual Cell Challenge co-winners.) **If you can't find a source naming it, delete it.**
- [ ] **Facts stretched to fit the story.** Does the source support the *point it is used for*, not just the fact itself? (First build: an Amazon materials-science deal was used as evidence that biology self-driving labs are scaling.)
- [ ] **Totals that don't add up.** Do totals match the sum of the disclosed rounds? (First build: ">$750M" where the rounds sum to about $650M.)
- [ ] **Broken or shortened URLs.** Did you fetch every URL you wrote? (First build: a shortened OpenAI URL that returned 404.)
- [ ] **The two files disagree.** Does the same claim carry the same tag, status and number in `entries.json`, `roadmap.json` and primer §7? (First build: Cellbricks was `Established` in the primer and `Engineering Extrapolation` in the HTML.)

### 6.2 Per-item checks

For each added or changed entry:

- [ ] Every number in `summary` and `status` has a `keyFacts` item with a `sourceUrl` that you fetched this run
- [ ] `sourceType` is filled in, and the epistemic tag is allowed by that source type (§3, §5)
- [ ] For clinical items: phase taken from the registry; n stated; species stated if not human; the date of the readout stated
- [ ] For DOIs: resolved through `https://doi.org/...` and the landing-page **title** matches the claimed paper
- [ ] For NCT IDs: the registry page's sponsor and intervention match the entry
- [ ] For financings: amount, round and date each come from one primary source; totals are computed and their components shown in `keyFacts`
- [ ] For names (people, models, products, teams): at least one source names them as you have
- [ ] Status badge uses factual wording (§4.3)
- [ ] `lastVerified` set to today; `lastChanged` and `history` updated if anything changed
- [ ] The same claim is consistent in `entries.json`, `roadmap.json` and primer §7

### 6.3 Per-run checks

- [ ] `data/*.json` parse cleanly (`python -m json.tool` or equivalent)
- [ ] Every URL in `data/*.json` returns 2xx or 3xx (lychee or a similar link checker). Any failure is either fixed or listed in the report
- [ ] `index.html` loads with no console errors, and the entry count matches `entries.json`
- [ ] A `log.json` entry exists for this run, even if nothing changed
- [ ] No entries were deleted (retired entries stay, §4.5)
- [ ] No unsourced numbers were added to the primer essay sections
- [ ] The site shows no test, debug or "automation" text

### 6.4 Adversarial self-review (last step)

Re-read every item you added or changed this run as if you were a skeptical biotech analyst trying to catch you out. For each one, ask: *"If I clicked the source link, would I find this exact claim, at this exact strength?"* If the answer is anything other than a confident yes, weaken the claim, add a source, or move it to the Watchlist.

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

## New entries
(name, layer, tag, one-line rationale, primary source)

## Verification results
- Items checked: N · Links checked: N · Link failures: N (listed)
- Failure-mode checks (§6.1): list any item that tripped a check and how you resolved it

## Watchlist (seen, not verified)
| Item | Where seen | What's missing |

## Primer flags (for owner review, not applied)
| Primer section | Current claim | Why it may be outdated or wrong | Source |

## Open questions for the owner
```

---

## 8. Hard rules

1. **Never invent a name, number, DOI, NCT ID, date or URL.** If you can't find it, leave it out.
2. **Never cite a source you didn't open in this run** for a figure you are adding or changing.
3. **Never delete an entry or rewrite history.** Retire and supersede instead.
4. **Never promote an epistemic tag without a new, stronger source.**
5. **Never edit primer §1–§6 during weekly runs.** Flag instead.
6. **Always write a log entry and an `UPDATE_REPORT.md`, even when nothing changed.**
7. **When in doubt, under-claim.** This dashboard is only useful if its owner can trust its status badges without re-checking them.
