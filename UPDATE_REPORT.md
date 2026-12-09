# Update Report — 2026-12-09
Window: 2026-12-09 → 2026-12-09   |   Run type: baseline-correction

## Headline
Executed the Phase A.1 source-hygiene, registry-alignment, primer, and viewer clean-up run (owner-authorized `baseline-correction`). Replaced every bare domain-root `keyFacts` citation with specific primary pages, corrected FutureHouse Robin's agents/candidate/Nature DOI, aligned United Therapeutics EXPAND and EXTEND to ClinicalTrials.gov Phase 1/2 records, restored eGenesis's >1-year dialysis-free milestone while demoting its epistemic tag pending a public kidney NCT record, promoted XPRIZE Healthspan to `Established` as an existence fact, reconciled Cellbricks' 2025 mouse press vs. Dec 9, 2026 company pilot release, and shipped all nine viewer fixes.

## Changes
*(One row per record in the top 2026-12-09 Phase A.1 log entry, matching one-to-one.)*

| Entry | Change type | From → To | Source |
|---|---|---|---|
| `futurehouse` | `correction` | Orchestrated Crow/Falcon/Owl/Phoenix/Finch; KL001 as primary candidate; blog update date → Orchestrates Crow, Falcon, and Finch only; ripasudil (ROCK inhibitor) as primary dry-AMD candidate + KL001 proposed circadian mechanism; *Nature* DOI `10.1038/s41586-026-10652-y` (May 19, 2026) | https://doi.org/10.1038/s41586-026-10652-y |
| `cellbricks-bioprint` | `correction` | `Preclinical (large-animal PR; FIH planned 2028)`; cited "published in mice" → `Preclinical (small-animal data 2025; large-animal pilot company-reported)`; cited Aug 2025 Rousselot mouse press (7 wk) + Dec 9, 2026 PR (6-wk MRI flow, Jan 2027 data expected, IND mid-2028, funding components) | https://cellbricks-therapeutics.com/cellbricks-reaches-e25-million-in-total-funding-to-advance-living-human-tissue-implants-toward-the-clinic/ |
| `virtual-cell-challenge` | `correction` | Cited SPA `virtualcellchallenge.org`; Cell DOI `asOf: 2026-08` → Re-cited 2026 winners and 6-line / 3-held-out metrics to Arc Nov 19, 2026 wrap-up; Cell DOI `asOf: 2026-09` | https://arcinstitute.org/news/virtual-cell-challenge-2026-wrap-up |
| `tahoe-100m` | `figure` | Cell DOI `asOf: 2026-08` → Cell DOI `asOf: 2026-09` per Crossref publication date | https://doi.org/10.1016/j.cell.2026.08.035 |
| `arpa-h-prospr` | `correction` | `Funded ($144M · 7 teams)` cited to program overview page → `Funded (up to $144M · 7 teams)` cited to Feb 24, 2026 ARPA-H award press release (milestone-contingent contracts) | https://arpa-h.gov/news-and-events/research-teams-add-more-healthy-years-americans-lives-they-age |
| `lila-sciences` | `correction` | `~$550M raised` cited to homepage; named Lila Iris & Flagship without accessible page → `$550M raised ($200M seed + $350M Series A)`; cited Amazon Dec 1, 2026 Discovery Labs PR; removed unsourced Lila Iris label | https://press.aboutamazon.com/2026/12/amazon-launches-discovery-labs-to-find-new-materials-faster |
| `newlimit` | `correction` | `~$650M+ raised` cited to blog root; included unsourced LNP/mRNA wording → `Preclinical · $435M Series C (Jun 2026)`; cited NewLimit Jun 2, 2026 Series C post & STAT News ($435M Series C, $130M Series B, $45M Oct 2025) | https://www.statnews.com/2026/06/02/longevity-startup-newlimit-announces-435-million-clinical-trial-financing/ |
| `altos-labs` | `correction` | Cited homepage root `altoslabs.com` → Cited Jan 2022 PR Newswire launch release ($3B) and dated ClinicalTrials.gov sponsor search (0 trials as of 2026-12-09) | https://clinicaltrials.gov/search?spons=Altos+Labs |
| `ai-aav-delivery` | `correction` | Cited domain roots; claimed human TfR1 for Apertura without accessible subpage → Re-cited Dyno ML capsid design and partnership model to `/gene-delivery` & `/approach` (Dyno-9zh, Dyno-yp2); toned Apertura wording to TfR1-targeting | https://www.dynotx.com/gene-delivery |
| `isomorphic-labs` | `correction` | Cited homepage root without AlphaFold 3 `keyFact` → Re-cited to Isomorphic Labs' May 2024 AlphaFold 3 announcement article with explicit AlphaFold 3 `keyFact` | https://www.isomorphiclabs.com/articles/alphafold-3-predicts-the-structure-and-interactions-of-all-of-lifes-molecules |
| `united-therapeutics-xeno` | `correction` | `Phase 1/2/3 clinical trials` cited to pipeline overview → `Phase 1/2 clinical trials (EXPAND & EXTEND)` verified directly from ClinicalTrials.gov `NCT06878560` (10 GE) & `NCT07224763` (GGTA1 KO Thymokidney) | https://clinicaltrials.gov/study/NCT06878560 |
| `egenesis-xeno` | `epistemic-demotion` | `Established` (IND PR only, missing >1 yr milestone & kidney NCT) → `Engineering Extrapolation` — restored Nov 23, 2026 >1 yr dialysis-free milestone (Molly Falco, MGH) alongside Sep 2025 IND PR; demoted pending public ClinicalTrials.gov kidney NCT record | https://egenesisbio.com/news-media/press-releases/egenesis-and-mass-general-brigham-announce-first-patient-to-surpass-one-year-of-dialysis-independence-following-porcine-kidney-transplant |
| `loyal-fda` | `correction` | FDA CVM TAS cited to company blog only → Added independent dvm360 trade press corroboration for Jan 2026 FDA CVM TAS acceptance and `loyal.com/clinical-trials` for 1,300-dog STAY study | https://www.dvm360.com/view/lifespan-extension-drug-in-development-for-senior-dogs-reaches-a-new-milestone |
| `retro-biosciences` | `correction` | `Phase 1 (RTR242)` without ANZCTR ID or Australia location → `Phase 1 Australia (RTR242)` with ANZCTR record `ACTRN12625001309486` | https://www.anzctr.org.au/Trial/Registration/TrialReview.aspx?ACTRN=12625001309486 |
| `biomarkers-consortium` | `correction` | Attributed ComputAgeBench to consortium; cited homepage; claimed multi-omic/uncertainty/causal drift → Cited ComputAgeBench preprint (`10.1101/2024.06.06.597715`, DNA methylation only, ComputationalAgingLab) & `agingconsortium.org/challenge` | https://doi.org/10.1101/2024.06.06.597715 |
| `cz-benchmarks` | `correction` | Cited GitHub repo root with generic task summary and `secondary` sourceType → Cited tasks API docs (alpha v0.15.1, 8 task families) with `sourceType: company` | https://chanzuckerberg.github.io/cz-benchmarks/autoapi/czbenchmarks/tasks/index.html |
| `afar-tame` | `correction` | Cited media-highlights page only with `secondary` sourceType → Added Barzilai et al. *Cell Metabolism* 2016 TAME design paper (`10.1016/j.cmet.2016.05.011`) and set AFAR page `sourceType: company` | https://doi.org/10.1016/j.cmet.2016.05.011 |
| `xprize-healthspan` | `epistemic-promotion` | `Open Unknown` without finalist news URL → `Established` (existence fact: $101M competition, 20 finalists; unproven human outcome in `bottleneckNote`) plus Aug 11, 2026 finalist news URL for 50–90 discrepancy | https://www.xprize.org/news/20-healthspan-finalist-teams-advance-in-the-race-to-extend-healthy-aging |
| `wyss-coray-organ-clocks` | `correction` | `accelerated aging in at least one organ` → `strongly accelerated aging in one organ` (~2% multi-organ), matching Oh et al. *Nature* 2023 | https://doi.org/10.1038/s41586-023-06802-1 |
| `evo-2` | `correction` | Described RNA and protein as separate modeled modalities → Clarified Evo 2 is a DNA language model with RNA/protein effects as downstream predictions | https://doi.org/10.1038/s41586-026-10176-5 |
| `gpt-4b-micro` | `correction` | Omitted >100 aa average divergence and used generic DNA-damage wording → Added >100 aa average divergence and exact gamma-H2AX immunostaining wording from OpenAI post | https://openai.com/index/accelerating-life-sciences-research-with-retro-biosciences/ |
| `life-bio-er100` | `correction` | Omitted OSK without c-Myc and June 2026 first-patient dosing release → Added June 9, 2026 first-patient-dosed release and explicitly noted OSK (OCT4, SOX2, KLF4 without c-Myc) | https://www.lifebiosciences.com/life-biosciences-announces-first-patient-dosed-in-phase-1-trial-of-er-100-for-optic-neuropathies/ |
| `arpa-h-front-brains` | `correction` | Omitted FRONT performer team Sophrosyne Biosciences and full BRAINS target region list → Added FRONT awardee record (Sophrosyne Biosciences, May 2026) and all 9 BRAINS target brain structures from `arpa-h.gov` | https://arpa-h.gov/explore-funding/awards?activity=351 |

*(Also amended the prior 2026-12-09 `baseline-correction` log entry per one-time punch-list authorization to add the 8 missing change records, reclassify `life-bio-er100` and `arpa-h-prospr` as `epistemic-promotion`, and remove `"test-run log artifact"` from its summary.)*

## New entries
None added in Phase A.1 (all 24 entries preserved and audited).

## Phase A.1 Punch List Status
- **A1 (FutureHouse):** Done — Crow/Falcon/Finch only, ripasudil primary candidate + KL001 circadian role, *Nature* DOI `10.1038/s41586-026-10652-y` (May 19, 2026), applied across JSON and primer.
- **A2 (Cellbricks):** Done — Status updated to `Preclinical (small-animal data 2025; large-animal pilot company-reported)`, Aug 2025 Rousselot mouse press (7 wk) and Dec 9, 2026 PR (6-wk MRI core flow without species/n, Jan 2027 fuller data expected, IND mid-2028, funding components) cited, removed from Watchlist, Dec 9 logged as separate history item.
- **A3 (Virtual Cell Challenge):** Done — Re-cited 2026 winners and 6-line / 3-held-out metrics to Arc's Nov 19, 2026 wrap-up; dropped `virtualcellchallenge.org` as `keyFact` source; set *Cell* DOI `asOf` to `2026-09` on both VCC and `tahoe-100m`.
- **A4 (Non-root `keyFacts`):** Done — Zero bare domain roots remain in `data/entries.json`. Note two edge cases documented under Open Questions: (1) `lila.ai/tech` and `lila.ai/news` did not mention `"Lila Iris"` and `flagshippioneering.com` returned 403, so `"Lila Iris"` and the Flagship label were removed per A4; (2) `aperturagtx.com` drops scripted HTTP fetches, so Dyno's `/gene-delivery` and `/approach` carry the verified `keyFacts` and Apertura is scoped conservatively to `TfR1-targeting`.
- **A5 (`Established` corroboration):** Done — Added independent `dvm360` press for `loyal-fda`, ClinicalTrials.gov `NCT06878560` & `NCT07224763` (both Phase 1/2) for `united-therapeutics-xeno`, ANZCTR `ACTRN12625001309486` for `retro-biosciences`, and demoted `egenesis-xeno` from `Established` to `Engineering Extrapolation` because no public ClinicalTrials.gov kidney NCT record was found (only `NCT07429838` RENEW liver support).
- **A6 (`egenesis-xeno` >1 yr milestone):** Done — Restored Nov 23, 2026 eGenesis/MGH release (Molly Falco, 58, transplanted Nov 22, 2025 at MGH under FDA Expanded Access) alongside Sep 8, 2025 IND release.
- **A7 (Log bookkeeping):** Done — Added top `ownerApproved: true` `baseline-correction` log entry; amended prior 2026-12-09 log entry with all 8 missing entries, `epistemic-promotion` tags for `arpa-h-prospr` and `life-bio-er100`, and removed `"test-run log artifact"`; kept 2026-12-08 as `initial-baseline`.
- **A8 (Smaller corrections):** Done — Wyss-Coray `"in one organ"`, Evo 2 DNA language model wording, XPRIZE Healthspan promoted to `Established` + Aug 11, 2026 finalist news URL, FutureHouse *Nature* DOI added.
- **B (Primer & README):** Done — Replaced tag-rubric block with single link to `UPDATE_SPEC.md §3`; applied all authorized §A fixes and restored all 8 verified facts; updated `README.md` to remove `"primary-source"` description of `keyFacts` and `"§1–§6 kept stable"`.
- **C (Viewer fixes):** Done — All 9 items implemented in `index.html`: `Promise.allSettled` partial load + conditional `file://` messaging + hide empty state on error; non-array banner + visible `data error` chip & `console.warn` for malformed baseline entries; `Last Updated` computed strictly from `log.json`; import validation/confirm/reset/collision prefixing; keyboard-reachable `<button>` for Import JSON; modal focus move/trap/restore; Markdown `|` and newline escaping; `▸`/`▾` fact-drawer indicators; `<noscript>` fallback.
- **D (Report & Validator):** Done — `UPDATE_SPEC.md` v1.1, `scripts/validate.py`, and `.github/workflows/validate.yml` installed; `python -I scripts/validate.py . --primer-base HEAD` passed with **0 errors**.

## Verification results
- **Validator (`python -I scripts/validate.py . --primer-base HEAD`):** `24 entries, 46 keyFacts, 3 log records — 0 errors, 2 warnings` *(the two expected warnings are `xprize-healthspan` §3c existence-fact note and `primer` §1–§6 owner-approved `baseline-correction`)*.
- **Items checked:** 24 entries, 46 `keyFacts`, 3 log records, 3 roadmap phases (`python -m json.tool` and local HTTP serving returned `200` on `/`, `/data/*.json`, and `/og-image.png`).
- **Links checked:** 63 unique URLs across `data/entries.json` and `data/log.json` · **Passed:** 60 (direct HTTP 200 or Crossref API 200 for bioRxiv DOIs) · **Automated-client failures:** 3:
  - `https://aperturagtx.com/` — WAF connection drop to scripted client (confirmed loading in browser).
  - `https://www.afar.org/tame-trial` — WAF connection drop to scripted client (confirmed loading in browser).
  - `https://www.anzctr.org.au/Trial/Registration/TrialReview.aspx?ACTRN=12625001309486` — HTTP 403 WAF response to scripted client.

## Watchlist (seen, not verified; none of these appear on the site)
| Item | Where seen | What's missing |
|---|---|---|
| Apertura Gene Therapy 2H 2026 clinical transition | Phase A.1 review note citing Apertura site | Accessible non-root Apertura page or registry filing confirming whether clinical dosing started in 2H 2026 |
| Loyal LOY-003 FDA milestone | Banner on `loyal.com` | Direct primary details on which FDA CVM section was accepted for LOY-003 |

## Primer flags (for owner review, not applied)
None — all authorized Phase A.1 edits in §B were applied cleanly; no other §1–§6 paragraphs were touched.

## Open questions for the owner
1. **United Therapeutics EXTEND Nov 20, 2026 press release URL:** `ir.unither.com` returned 404 on the shortened slug and `businesswire.com` returned 403 to scripted fetch, so `united-therapeutics-xeno` currently cites the two official ClinicalTrials.gov registry records (`NCT06878560` & `NCT07224763`) directly. Let me know if you want to add a specific verified IR press-release URL for the Nov 20 first transplant.
2. **Lila Sciences "Lila Iris" & Flagship Pioneering:** Because `flagshippioneering.com` returned 403 and `lila.ai/tech` + `lila.ai/news` did not name `"Lila Iris"`, both were removed per A4. Let me know if you have a specific accessible page naming them that you want cited.
