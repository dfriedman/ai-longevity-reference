# Update Report — 2026-12-09
Window: 2026-12-08 → 2026-12-09   |   Run type: baseline-correction

## Headline
Completed Phase A architectural restructure (moving tracked data into `data/entries.json`, `data/log.json`, and `data/roadmap.json`) and applied all 19 independent audit corrections across the JSON data, interactive viewer, and narrative primer. One live primary-source finding emerged during verification: Cellbricks Therapeutics published a December 9, 2026 press release announcing ~€25M total funding and company-reported preclinical large-animal blood-supply connection for CBX-101 (first-in-human planned 2028), while published peer-reviewed in vivo data remains in mice.

## Changes
| Entry | Change type | From → To | Source |
|---|---|---|---|
| `wyss-coray-organ-clocks` | `correction` | Cited ~20% accelerated-aging stat solely to *Nat Med* 2025 → Cited *Nature* 2023 for ~20% figure and added *Nat Med* 2025 UK Biobank findings (`n=44,498`, 11 organs, AD HR ~3.1) | https://doi.org/10.1038/s41586-023-06802-1 |
| `tahoe-100m` | `correction` | `>1,200 drugs` → `379 drugs (~1,100 drug–dose conditions)`; confirmed *Cell* 2026 DOI title via Crossref | https://doi.org/10.1016/j.cell.2026.08.035 |
| `virtual-cell-challenge` | `correction` | Unverified 2026 co-winners & *Cell* 2026 title → Confirmed *Cell* 2026 DOI title via Crossref and verified BioInsight AI Lab (CellularAI), FlowState, and X-Team (Xaira) directly on `virtualcellchallenge.org` | https://virtualcellchallenge.org/ |
| `biomarkers-consortium` | `epistemic-demotion` | `Established` → `Engineering Extrapolation` (benchmark tooling rubric §3) | https://github.com/ComputationalAgingLab/ComputAge |
| `cz-benchmarks` | `epistemic-demotion` | `Established` → `Engineering Extrapolation` (benchmark tooling rubric §3) | https://github.com/chanzuckerberg/cz-benchmarks |
| `boltz-2` | `epistemic-demotion` | `Established` → `Engineering Extrapolation`; labeled explicitly as bioRxiv preprint | https://doi.org/10.1101/2025.06.14.659707 |
| `arpa-h-prospr` | `status` | `Active ($144M · 7 Teams)` → `Funded ($144M · 7 teams)`; epistemic set to `Established` for federal program funding existence fact | https://arpa-h.gov/explore-funding/programs/prospr |
| `xprize-healthspan` | `correction` | `ages 50–90` → `ages 50–80` per official competition page (noted 50–90 August 2026 news discrepancy in `keyFacts`) | https://www.xprize.org/competitions/healthspan |
| `lila-sciences` | `correction` | `Scaling (>$500M + $100M AWS)` used as biology evidence → `~$550M raised`; clarified Dec 2026 Amazon Discovery Labs (up to $100M) is an Amazon materials-discovery partnership | https://www.lila.ai/news/media-coverage-roundup-for-amazon-discovery-labs |
| `futurehouse` | `correction` | Listed Robin as one of several agents → Clarified Robin is the multi-agent system orchestrating Crow, Falcon, Owl, Phoenix, and Finch; noted human-run wet-lab validation (*Nature*, May 2026) | https://www.futurehouse.org/research/demonstrating-end-to-end-scientific-discovery-with-robin-a-multi-agent-system |
| `gpt-4b-micro` | `link-fix` | Broken 404 OpenAI URL; `50× more potent`; `In Vitro Validated` → Canonical 200 URL; `>50× increase in expressing stem cell reprogramming markers`; status `In vitro (Aug 2025)` | https://openai.com/index/accelerating-life-sciences-research-with-retro-biosciences/ |
| `life-bio-er100` | `correction` | `Phase 1/2A (Oct 2026)` / `clean safety` / `Open Unknown` → `Phase 1 · interim n=3` (registry phase, Day 56 well-tolerated in `n=3`, 2/3 visual field signals); `Engineering Extrapolation` | https://clinicaltrials.gov/study/NCT07290244 |
| `newlimit` | `correction` | `>$750M total` → `~$650M+ raised; $435M Series C (Jun 2026)` | https://blog.newlimit.com/ |
| `retro-biosciences` | `correction` | `$1.8B-valued` without primary citation → Cited May 22, 2026 `retro.bio` post confirming `$1.8B pre-money valuation` and RTR242 Phase 1 | https://www.retro.bio/blog/fundraise-2026 |
| `ai-aav-delivery` | `correction` | Claimed ML-designed hTfR1 capsids evading neutralizing antibodies for both companies → Removed unsupported antibody-evasion claim; credited ML design to Dyno and engineered TfR1 CapX BBB transport to Apertura | https://www.dynotx.com/ |
| `cellbricks-bioprint` | `correction` | `Large-Animal Validated` + primer `Established` + unsourced autologous/full-core claims → `Preclinical (large-animal PR; FIH planned 2028)`; harmonized `Engineering Extrapolation` in both files; cited Dec 9, 2026 primary release (~€25M total, CBX-101) | https://cellbricks-therapeutics.com/cellbricks-reaches-e25-million-in-total-funding-to-advance-living-human-tissue-implants-toward-the-clinic/ |
| `arpa-h-front-brains` | `correction` | `Active Federal Initiative` (BRAINS) → `FRONT active · BRAINS exploratory (no awards yet)` verified from `arpa-h.gov` solicitation status | https://arpa-h.gov/explore-funding/initiatives-and-sprints/brains |
| `data/log.json` & `data/roadmap.json` | `correction` | Deleted test-run log artifact; replaced `routine clinical pig-kidney xenotransplants` with `first regulatory approval decisions for xenokidneys`; removed unsourced `5–15 year` healthspan figure and tagged 2030–2035 phase `Open Unknown`; removed unsourced multipliers in primer §5/Trap 4 | https://dfriedman.github.io/ai-longevity-reference/ |

## New entries
None added in Phase A (all 24 baseline entries preserved and upgraded to §2.2 schema).

## Verification results
- **Items checked:** 24 entries, 2 log records, 3 roadmap phases (`python verify_phase_a.py` passed `SCHEMA_OK`, local HTTP serving returned `200` on `/`, `/data/*.json`, `/og-image.png`, and `/ai_longevity_first_principles_primer.md`).
- **Links checked:** 48 unique URLs in `data/entries.json` and `data/log.json` · **Passed:** 46 (43 direct HTTP 200 + 3 bioRxiv DOIs verified HTTP 200 via Crossref API where bioRxiv WAF returned 403 to scripted clients) · **Link failures (automated client):** 2:
  - `https://aperturagtx.com/` — `Remote end closed connection without response` (automated client WAF/TLS drop; domain verified live via search grounding).
  - `https://www.afar.org/tame-trial` — `Remote end closed connection without response` (automated client WAF/TLS drop; canonical AFAR TAME URL).
- **Failure-mode checks (§6.1):**
  - *Status inflation:* Fixed Cellbricks (`Validated` removed, preclinical PR clearly distinguished from published mouse data), ER-100 (`Phase 1 · interim n=3` aligned to ClinicalTrials.gov registry), BRAINS (`Exploratory topic (no awards yet)`), Lila (`Scaling` removed), GPT-4b micro (`Validated` removed).
  - *Misattributed statistics:* Split Wyss-Coray ~20% figure (*Nature* 2023) from UK Biobank `n=44,498` / AD HR ~3.1 (*Nature Medicine* 2025).
  - *Unit/count confusion:* Fixed Tahoe-100M (`379 drugs (~1,100 drug–dose conditions)`), GPT-4b micro (`>50× increase in expressing stem cell reprogramming markers`).
  - *Plausible filler:* Verified all 3 Virtual Cell Challenge 2026 winning teams directly inside `virtualcellchallenge.org` HTML payload (`BioInsight AI Lab / CellularAI`, `FlowState`, `X-Team / Xaira Therapeutics`).
  - *Facts stretched:* Clarified Lila–Amazon Discovery Labs ($100M) is an Amazon materials-science program, not longevity biology evidence.
  - *Totals:* Corrected NewLimit to `~$650M+ raised; $435M Series C (Jun 2026)` and Retro to `$1.8B pre-money valuation`.
  - *Broken URLs:* Fixed OpenAI 404 URL to canonical `.../accelerating-life-sciences-research-with-retro-biosciences/`; replaced 404/redirecting press links with verified HTTP 200 URLs.
  - *File consistency:* Harmonized epistemic tags, statuses, and figures across `data/entries.json`, `data/roadmap.json`, and `ai_longevity_first_principles_primer.md` §1–§8.

## Watchlist (seen, not verified)
| Item | Where seen | What's missing |
|---|---|---|
| Cellbricks CBX-101 large-animal vascular integration data | Dec 9, 2026 company press release (`cellbricks-therapeutics.com`) | Peer-reviewed publication or preprint detailing species, sample size (`n`), duration, and histology |
| NewLimit exact cumulative round-by-round breakdown | Secondary trackers (~$682M) & June 2026 Series C ($435M) press | Single primary NewLimit blog/press link listing all prior seed/A/B amounts |
| Loyal LOY-003 FDA milestone | Banner on `loyal.com` homepage (Dec 2026) | Direct FDA CVM / Loyal announcement details for LOY-003 |

## Primer flags (for owner review, not applied)
None — Phase A §2.4 authorized one-time synchronization of primer §1–§6 with the 19 corrections. Starting with the first weekly run, primer §1–§6 will remain read-only and any future discrepancies will be flagged here.

## Open questions for the owner
1. Both `https://aperturagtx.com/` and `https://www.afar.org/tame-trial` drop automated HTTP clients (likely WAF/bot filtering). Confirm in your browser whether they load normally, or let me know if you prefer swapping them to alternate primary links (e.g., an AFAR/PubMed TAME design paper DOI or Apertura press release).
2. In `ai_longevity_first_principles_primer.md`, would you like to keep the local-only `ai_longevity_reference.html` file in your folder or retire it now that `index.html` + `data/*.json` is the single live viewer?
