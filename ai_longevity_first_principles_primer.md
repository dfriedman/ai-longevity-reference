# From Bits to Biology: A First-Principles Primer & Living Reference on AI and Longevity

*Living Reference — Last Updated: December 9, 2026*

> [!IMPORTANT]
> **The Core Thesis:** Aging is not a software bug waiting for a smarter model to spot a typo. It is a multi-scale physical, chemical, and evolutionary decay process unfolding across trillions of cells over decades. Advanced AI can compress the *search* and *design* layers of longevity science substantially—as demonstrated in 2025–2026 by AI-redesigned reprogramming proteins and zero-shot virtual cell models—but real breakthroughs in human lifespan will stall unless AI is paired with five hard-world unlocks: **causal short-term biomarkers**, **perturbational human data**, **in vivo tissue delivery**, **closed-loop physical experimentation**, and **regulatory pathways for healthy aging**.

### Quick Navigation
- [Executive Summary](#executive-summary)
- [1. First-Principles Definition: Why Aging Is Uniquely Hard](#1-first-principles-definition-why-aging-is-uniquely-hard)
- [2. Where AI Has Real Leverage vs. Where It Hits a Physical Wall](#2-where-ai-has-real-leverage-vs-where-it-hits-a-physical-wall)
- [3. The Prerequisite Stack: What Actually Needs to Be Built](#3-the-prerequisite-stack-what-actually-needs-to-be-built)
- [4. Beyond Pharmacology: Radical & Non-Pharmacological Longevity Paths](#4-beyond-pharmacology-radical--non-pharmacological-longevity-paths)
- [5. Critical Path, True Bottlenecks & Staged Roadmap](#5-critical-path-true-bottlenecks--staged-roadmap)
- [6. Five Common Traps & Misconceptions](#6-five-common-traps--misconceptions)
- [7. Living Source Registry & Watchlist](#7-living-source-registry--watchlist) *(synced with `data/entries.json`)*
- [8. Research Log & Update Template](#8-research-log--update-template) *(synced with `data/log.json`)*

---

## Executive Summary

Over 2025–2026, the intersection of AI and longevity crossed a historic threshold. AI models progressed from predicting static protein shapes to redesigning Yamanaka factors SOX2 and KLF4 for a **>50× increase in expressing stem cell reprogramming markers *in vitro*** (OpenAI & Retro Biosciences' [GPT-4b micro](https://openai.com/index/accelerating-life-sciences-research-with-retro-biosciences/)), benchmarking zero-shot cellular perturbation prediction across unseen cell contexts ([Arc Institute's 2026 Virtual Cell Challenge](https://virtualcellchallenge.org/)), and proposing novel therapeutic mechanisms via multi-agent discovery systems ([FutureHouse's Robin](https://www.futurehouse.org/research/demonstrating-end-to-end-scientific-discovery-with-robin-a-multi-agent-system)). Simultaneously, the first human Phase 1 partial epigenetic reprogramming trial ([Life Biosciences' ER-100 / NCT07290244](https://clinicaltrials.gov/study/NCT07290244)) reported interim tolerability through Day 56 in three participants (`n=3`) with preliminary visual-field improvement signals in two of three in October 2026, while [ARPA-H's PROSPR](https://arpa-h.gov/explore-funding/programs/prospr) program committed up to \$144 million across seven teams to build 1–3 year clinical resilience endpoints.

Yet a massive chasm remains between *accelerating early lab discovery* and *reliably adding decades of healthy human life*. To understand what must happen next—and to evaluate new headlines as they arrive—this document separates timeless first-principles constraints from fast-moving experimental evidence.

Tags follow the rubric in [UPDATE_SPEC.md §3](./UPDATE_SPEC.md).

---

## 1. First-Principles Definition: Why Aging Is Uniquely Hard

Evolution optimizes organisms to survive long enough to reproduce and raise offspring; once reproductive value drops, natural selection loses its grip. Aging is not a single malicious program—it is the progressive failure of maintenance, repair, and information fidelity across multiple physical scales simultaneously.

### The Four Physical Buckets of Aging

1. **Structural & Molecular Garbage (Hardware Wear)** `[Established]`
   - **DNA damage & somatic mutations:** Radiation, replication errors, and reactive oxygen species scar our genomes daily. Some cells accumulate mutations that drive cancer or functional decline.
   - **Protein misfolding & aggregate buildup:** Cells rely on recycling machinery (autophagy and lysosomes) to clear bent or clumped proteins. As these garbage disposals lose acidity and efficiency, toxic aggregates accumulate (as in Alzheimer's and Parkinson's).
   - **Extracellular matrix (ECM) stiffening:** Even if every cell were made youthful, cells sit inside a scaffolding of collagen and elastin. Over decades, sugars spontaneously fuse to these structural proteins (crosslinking/glycation), turning flexible arteries, lungs, and skin brittle. Cells have almost no native enzymes to reverse these chemical welds.

2. **Epigenetic & Informational Drift (Software Corruption)** `[Established]`
   - Every cell in your body holds essentially the same DNA manual, but a neuron reads the "neuron chapter" and a liver cell reads the "liver chapter" using chemical bookmarks called the **epigenome**.
   - Over time, repeated DNA repair and environmental stress smudge these bookmarks. Cells don't forget *everything*, but their gene expression becomes noisy—turning on inflammatory genes they shouldn't and silencing maintenance genes they need.

3. **Cellular Attrition & Toxic Bystanders (Workforce Collapse)** `[Established]`
   - **Senescence:** Damaged cells sometimes enter a zombie-like state—refusing to divide (to prevent cancer) yet refusing to die. Instead, they secrete inflammatory signals (SASP) that poison neighboring healthy cells.
   - **Stem cell exhaustion:** Tissue regeneration slows because reserve pools of stem cells shrink or lose potency.
   - **Mitochondrial dysfunction:** Cellular power plants accumulate mutations and leak energy, starving high-demand organs like the heart and brain.

4. **Systemic & Emergent Failure (Network Collapse)** `[Established]`
   - Organs do not age in isolation or at the same speed. Plasma proteomics studies led by Tony Wyss-Coray's group demonstrated that nearly **20% of adults show strongly accelerated aging in one organ**—and **~2% show rapid multi-organ aging** ([Oh et al., *Nature* 2023](https://doi.org/10.1038/s41586-023-06802-1))—while a follow-up UK Biobank study (`n=44,498`, 11 organs) found roughly one-third of participants had at least one organ with extreme age (aged or youthful), with extremely aged brains carrying ~3.1× higher Alzheimer's risk ([Oh et al., *Nature Medicine* 2025](https://doi.org/10.1038/s41591-025-03798-1)).
   - Failing systems drag down healthy ones: an aging immune system fails to clear senescent cells, accelerating vascular stiffening, which starves the brain and drives dementia.

### Why Longevity Breaks the Standard Drug-Discovery Playbook

Modern pharma—and most AI drug discovery—was built for **acute or single-target diseases**: find one broken protein, design a small molecule that binds tightly to it, and measure whether patients survive longer over 12–24 months. Aging breaks every piece of that model:

| Dimension | Standard Drug Discovery (e.g., Oncology) | Longevity / Anti-Aging Intervention |
| :--- | :--- | :--- |
| **Causality** | Often 1–3 dominant pathways | Interlocking network of dozens of pathways across organs |
| **Readout Speed** | Weeks to months (tumor shrinkage, viral load) | Decades if measuring human lifespan directly |
| **Animal Translation** | Imperfect, but tumor/infection mechanics often map well | Notoriously poor—mice live ~2–3 years, die mostly of cancer, and respond to drugs that fail in humans |
| **Safety Bar** | High tolerance for side effects in dying patients | Near-zero tolerance for severe side effects in healthy 45-year-olds |
| **Regulatory Endpoint** | Clear FDA disease definition | "Aging" is not an FDA-approved indication; multi-morbidity endpoints are still being forged |

> [!NOTE]
> **Why AlphaFold Didn't "Solve Aging":** Predicting a protein's 3D shape (AlphaFold 2/3) or even its drug-binding affinity ([Boltz-2](https://github.com/jwohlwend/boltz), [bioRxiv preprint 2025](https://doi.org/10.1101/2025.06.14.659707), ~1,000× faster than physics-based FEP) solves a *static local geometry problem*. Aging is a *dynamic, multi-scale, out-of-equilibrium systems problem* where we rarely even know which combination of targets will safely reverse decline in a living human.

---

## 2. Where AI Has Real Leverage vs. Where It Hits a Physical Wall

To avoid magical thinking, map the longevity R&D pipeline end-to-end and separate **bits bottlenecks** (search, pattern recognition, sequence/circuit design) from **atoms bottlenecks** (measuring living tissue, delivering payloads past immune barriers, waiting for biological time to elapse).

```mermaid
flowchart LR
    A["1. Hypothesis & Target Discovery<br/>(High AI Leverage)"] --> B["2. Molecular & Circuit Design<br/>(Very High AI Leverage)"]
    B --> C["3. In Vitro / Organoid Testing<br/>(Medium Leverage via Robotics)"]
    C --> D["4. In Vivo Tissue Delivery<br/>(Major Physical Bottleneck)"]
    D --> E["5. Human Trials & Endpoints<br/>(Severe Time & Reg Bottleneck)"]
    E -.->|"Slow, Sparse Feedback Loop"| A
```

### Where Advanced AI Genuinely Moves the Needle
1. **Navigating Combinatorial Design Spaces:** Human biology runs on proteins, RNA, and regulatory circuits whose possible combinations dwarf the number of atoms in the universe. In August 2025, [OpenAI and Retro Biosciences](https://openai.com/index/accelerating-life-sciences-research-with-retro-biosciences/) demonstrated **GPT-4b micro**—a specialized model trained on protein sequences and interaction rules—which redesigned two Yamanaka reprogramming factors (**SOX2** and **KLF4**, generating **RetroSOX** and **RetroKLF** variants differing from wild type by **>100 amino acids on average**), achieving a **>50× increase in expressing stem cell reprogramming markers** and **lower DNA-damage markers ($\gamma$-H2AX) *in vitro***.
2. **Compressing Molecular Screening:** Open foundation models like [Boltz-2](https://github.com/jwohlwend/boltz) ([preprint](https://doi.org/10.1101/2025.06.14.659707)) and proprietary stacks like [Isomorphic Labs](https://www.isomorphiclabs.com/articles/alphafold-3-predicts-the-structure-and-interactions-of-all-of-lifes-molecules) can predict 3D biomolecular complexes and binding affinities far faster than traditional physics-based Free-Energy Perturbation (FEP), compressing early ligand screening substantially.
3. **Finding Multi-Omic Patterns Across Millions of Cells:** Deep generative models (transformers, conditional transport, and flow-matching architectures) learn compressed maps of cellular states across tens of millions of cells and predict how nudging gene *X* ripples across gene network *Y*.
4. **Orchestrating Scientific Reasoning & Hypothesis Search:** Multi-agent systems—such as [FutureHouse's Robin](https://doi.org/10.1038/s41586-026-10652-y) (*Nature*, May 19, 2026), which orchestrates **Crow**, **Falcon**, and **Finch** to identify **ripasudil** (a ROCK inhibitor) as a dry-AMD candidate and propose circadian modulation with **KL001** (with human researchers executing the physical experiments)—and robotic autonomous labs like [Lila Sciences](https://www.lila.ai/news) aim to accelerate iterative experimental search.

### Where AI Hits a Hard Wall (No Matter How Smart the Model Gets)
1. **Garbage In, Correlative Out:** You cannot extract causal human aging laws purely by training bigger models on observational health records or static blood draws. Without *perturbational* data (what happens when you actually push on the system), AI confuses downstream symptoms for root causes.
2. **Biological Wall-Clock Time:** An AI can generate hypotheses far faster than a human team, but it cannot force a human liver cell to divide faster than biochemistry allows, nor finish a multi-year clinical trial in a weekend—*unless* we validate short-term causal biomarkers.
3. **The Delivery & Immune Barrier:** Designing an effective gene-reprogramming cocktail is useless if injecting it into the bloodstream causes the vast majority of the payload to accumulate in the liver, triggers a dangerous immune response, or fails to cross the blood-brain barrier.
4. **The Sim-to-Real Gap in Living Organisms:** A molecule that improves markers in cultured cells frequently causes tumors, fibrosis, or organ toxicity inside a living mammal with an active immune system and complex blood flow.

---

## 3. The Prerequisite Stack: What Actually Needs to Be Built

For AI to deliver genuine multi-decade gains in human healthspan, five interconnected layers must mature together. Missing any single layer breaks the chain.

### Layer 1: Measurement & Causal Biomarkers (Solving the Feedback Loop)
* **Why It Matters:** AI learns fast only when it gets fast, accurate feedback. Waiting to see if humans live longer takes decades.
* **State of the Art (Dec 2026):** Epigenetic "aging clocks" (Horvath, PhenoAge, GrimAge) predict chronological age and mortality risk well `[Established]`, and plasma proteomics enabled **organ-specific aging clocks** ([Oh et al., *Nature* 2023](https://doi.org/10.1038/s41586-023-06802-1); [Oh et al., *Nature Medicine* 2025](https://doi.org/10.1038/s41591-025-03798-1)) `[Established]`. However, traditional clocks conflate *causal drivers of aging* with *harmless passengers* or *protective adaptations*—meaning a drug can sometimes shift a clock without extending life.
* **Active Benchmarks & Unlocks:**
  - The [Biomarkers of Aging Consortium](https://www.agingconsortium.org/challenge) runs standardization challenges for aging biomarkers, while ComputationalAgingLab's [ComputAgeBench](https://doi.org/10.1101/2024.06.06.597715) ([GitHub](https://github.com/ComputationalAgingLab/ComputAge)) benchmarks DNA methylation aging clocks `[Engineering Extrapolation]`.
  - [ARPA-H's PROSPR](https://arpa-h.gov/news-and-events/research-teams-add-more-healthy-years-americans-lives-they-age) program (up to \$144M over five years in milestone-contingent contracts across 7 performer teams) `[Established]` funds 1–3 year clinical trial designs for healthspan.
  - [XPRIZE Healthspan](https://www.xprize.org/competitions/healthspan) (\$101M, 20 finalist teams) `[Established]` challenges teams to demonstrate **≥10-year restoration (goal: 20 years) across muscle, cognitive, and immune function** in adults aged 50–80 (whether any finalist achieves this remains an `[Open Unknown]`).
* **What Must Happen Next:** **Interventional validation**—longitudinal datasets proving that moving a specific set of causal molecular biomarkers *reliably predicts* reduced disease and extended healthspan across multiple independent drugs `[Open Unknown]`.
* **AI's Role:** Co-driver (extracting multi-omic signatures and causal graphs from longitudinal cohorts), strictly dependent on real human clinical validation.

### Layer 2: Perturbational Data & Self-Driving Labs (Solving the Data Bottleneck)
* **Why It Matters:** LLMs worked because the internet gave them trillions of tokens of text. Biology had no equivalent "internet of causal cell reactions"—and academic literature systematically hides negative results, which AI models need to learn boundaries.
* **State of the Art (Dec 2026):**
  - Massive perturbational atlases have arrived. **Tahoe-100M** ([Cell 2026](https://doi.org/10.1016/j.cell.2026.08.035); [bioRxiv 2025](https://doi.org/10.1101/2025.02.20.639398)), open-sourced inside the [Arc Virtual Cell Atlas](https://github.com/ArcInstitute/arc-virtual-cell-atlas), mapped **100 million single cells** across **379 distinct drugs (~1,100 drug–dose conditions)** in 50 cancer cell lines, paired with **scBaseCount** ([bioRxiv 2025](https://doi.org/10.1101/2025.02.27.640494)) `[Established]`.
  - [FutureHouse's Robin](https://doi.org/10.1038/s41586-026-10652-y) (*Nature*, May 19, 2026) orchestrates Crow, Falcon, and Finch; it identified **ripasudil** (a ROCK inhibitor) as a dry-AMD candidate and also proposed circadian modulation with **KL001**, with human researchers executing the physical wet-lab experiments `[Engineering Extrapolation]`. Meanwhile, [Lila Sciences](https://www.lila.ai/news) (\$550M raised: \$200M seed + \$350M Series A) is building robotic autonomous labs, though its December 1, 2026 [Amazon Discovery Labs partnership](https://press.aboutamazon.com/2026/12/amazon-launches-discovery-labs-to-find-new-materials-faster) targets industrial materials (coolants, fuels, packaging) rather than longevity biology `[Engineering Extrapolation]`.
* **The Critical Gap:** Most massive single-cell datasets today (including Tahoe-100M) come from **immortalized cancer cell lines** because they are cheap and easy to grow. Cancer cells are biologically bizarre—evolved *not* to age normally. Longevity needs massive perturbational atlases of **primary aged human tissues, 3D organoids, and multi-cell-type co-cultures**, complete with standardized negative results.
* **What Must Happen Next:** Automated wet labs must substantially reduce the cost and turnaround time of multi-omic profiling on *aged primary human organoids*, turning biology into an active-learning loop where AI requests the experiments that maximally reduce its own uncertainty `[Engineering Extrapolation]`.
* **AI's Role:** Driver of experimental selection (active learning), consumer of physical wet-lab data.

### Layer 3: Multi-Scale Biological Modeling ("Virtual Cells" to "Virtual Physiology")
* **Why It Matters:** Even with robotic labs, you cannot physically test every combination of drugs across hundreds of human cell types and doses. We need *in silico* simulators reliable enough to screen out poor candidates before touching a pipette—and flag emergent toxicity before human trials.
* **State of the Art (Dec 2026):**
  - Genomic foundation models like [Evo 2](https://github.com/ArcInstitute/evo2) ([Nature 2026](https://doi.org/10.1038/s41586-026-10176-5)) `[Established]` are DNA language models across all domains of life, with downstream predictions for RNA and protein effects.
  - Standardized evaluation arrived via the Chan Zuckerberg Initiative's alpha [cz-benchmarks](https://chanzuckerberg.github.io/cz-benchmarks/autoapi/czbenchmarks/tasks/index.html) and Arc Institute's [Virtual Cell Challenge](https://arcinstitute.org/news/virtual-cell-challenge-2026-wrap-up) ([Cell 2026](https://doi.org/10.1016/j.cell.2026.08.004); [GitHub resources](https://github.com/ArcInstitute/arc-virtual-cell-atlas/tree/main/virtual-cell-challenge)) `[Engineering Extrapolation]`. The 2026 Challenge tested **zero-shot prediction across six cell lines, with three held out for final testing** (300 CRISPRi knockdowns); official winners were **BioInsight AI Lab / Illumina (CellularAI, 1st)**, **FlowState (2nd)**, and **X-team / Xaira Therapeutics (3rd)**.
* **The Critical Gap:** Predicting gene expression shortly after a CRISPR edit in an isolated cell is still far from simulating a living organ—let alone how reprogramming liver cells affects kidney inflammation, blood pressure, and cancer risk two years later. Current models also struggle with **mechanistic physics** (fluid dynamics, mechanical stiffness, metabolic flux) and **long-horizon stability**.
* **What Must Happen Next:** Hybrid architectures fusing **learned foundation models** with **explicit biophysical and physiological constraints**, spanning four nested scales: *molecules → single cells → 3D tissues/organoids → whole-body physiology* `[Open Unknown]`.
* **AI's Role:** Primary driver—this is the core algorithmic frontier of AI for biology.

### Layer 4: Intervention & Delivery Engineering (Solving the "Last Mile" into Aged Tissues)
* **Why It Matters:** Aging hits every organ, including hard-to-reach tissues like the brain, heart, cartilage, and bone marrow. Even a promising rejuvenation gene circuit fails if it cannot be delivered safely, repeatedly, and selectively to the right cells without triggering cancer or immune rejection.
* **State of the Art (Dec 2026):**
  - **Partial Epigenetic Reprogramming Enters Humans:** Following FDA IND clearance in early 2026 and first-patient dosing in [June 2026](https://www.lifebiosciences.com/life-biosciences-announces-first-patient-dosed-in-phase-1-trial-of-er-100-for-optic-neuropathies/), [Life Biosciences](https://www.lifebiosciences.com/life-biosciences-announces-first-in-human-data-from-ongoing-phase-1-trial-evaluating-er-100-in-optic-neuropathies/) is conducting a Phase 1 trial of **ER-100** ([NCT07290244](https://clinicaltrials.gov/study/NCT07290244), intravitreal AAV-delivered inducible **OSK—OCT4, SOX2, and KLF4 without c-Myc**—with oral doxycycline, est. `n=18`) in optic neuropathies. Interim October 8, 2026 data (`n=3` OAG participants at Dose Level 1) showed tolerability through Day 56 and preliminary visual-field improvement signals in 2 of 3, with DSMB clearance to Dose Level 2 `[Engineering Extrapolation]`.
  - **Epigenetic Reprogramming for Liver & Systemic Aging:** [NewLimit](https://blog.newlimit.com/p/newlimit-raises-435m-led-by-founders) ([STAT News](https://www.statnews.com/2026/06/02/longevity-startup-newlimit-announces-435-million-clinical-trial-financing/), \$435M Series C in June 2026 following \$130M Series B in May 2025 and \$45M in Oct 2025) develops epigenetic reprogramming medicines targeting aged human liver cells (with metabolic, vascular, and immune programs), planning its first human trial in 2027 `[Engineering Extrapolation]`.
  - **Small-Molecule & Foundational Pipelines:** [Retro Biosciences](https://www.retro.bio/blog/fundraise-2026) has oral autophagy candidate **RTR242** in Phase 1 clinical testing in **Australia** ([ACTRN12625001309486](https://www.anzctr.org.au/Trial/Registration/TrialReview.aspx?ACTRN=12625001309486)) alongside reprogramming and cell-therapy programs, announcing a May 22, 2026 initial close at a \$1.8B pre-money valuation `[Engineering Extrapolation]`; [Altos Labs](https://www.prnewswire.com/news-releases/altos-labs-launches-with-the-goal-to-transform-medicine-through-cellular-rejuvenation-programming-301463541.html) (\$3B launch funding, Jan 2022) continues preclinical research with 0 registered ClinicalTrials.gov trials as of Dec 9, 2026 `[Open Unknown]`.
  - **Breaking the Delivery Bottleneck:** Next-generation CNS viral delivery includes ML-guided AAV capsid design at [Dyno Therapeutics](https://www.dynotx.com/gene-delivery) (partnered platform; 2026 BBB-crossing capsids Dyno-9zh and Dyno-yp2) and engineered *TfR1*-targeting CNS capsids (*TfR1 CapX*) at [Apertura Gene Therapy](https://aperturagtx.com/). Meanwhile, **extrahepatic LNPs** using ApoE-evading ionizable lipids and targeting ligands are working to move non-viral payloads beyond liver sequestration `[Engineering Extrapolation]`.
* **The Critical Gap:**
  1. **Re-dosability & Immunogenicity:** Viral vectors (AAVs) typically face neutralizing antibody barriers to re-dosing; lifelong rejuvenation likely requires safe, re-dosable non-viral vehicles.
  2. **Cancer Guardrails:** Partial reprogramming walks a tightrope between *rejuvenation* and *dedifferentiation* (erasing cell identity and causing tumors).
  3. **Extracellular Matrix (ECM) Repair:** Epigenetic reprogramming targets *cells*, not crosslinked collagen or elastin outside them `[Open Unknown]`.
* **AI's Role:** High leverage in designing novel capsids, ionizable lipids, cell-type-specific genetic switches, and multi-target combinations.

### Layer 5: Validation, Clinical Trials & Regulation (Solving the Institutional Bottleneck)
* **Why It Matters:** Even a safe, working anti-aging therapy cannot reach patients broadly if regulators lack accepted endpoints and health systems cannot finance multi-decade trials.
* **State of the Art (Dec 2026):**
  - **Veterinary Pathfinder:** [Loyal](https://loyal.com/clinical-trials) secured FDA Center for Veterinary Medicine acceptance of both Reasonable Expectation of Effectiveness (RXE) and Target Animal Safety ([TAS, Jan 2026](https://loyal.com/posts/loy-002-tas); [dvm360](https://www.dvm360.com/view/lifespan-extension-drug-in-development-for-senior-dogs-reaches-a-new-milestone)) sections for senior-dog longevity candidate **LOY-002**, supported by its fully enrolled **1,300-dog STAY study** across 70 U.S. veterinary practices `[Established]`.
  - **Human Multi-Morbidity Strategy:** Human biotechs currently target specific age-related diseases first (glaucoma, liver disease, neurodegeneration), while [ARPA-H PROSPR](https://arpa-h.gov/news-and-events/research-teams-add-more-healthy-years-americans-lives-they-age) and proposed frameworks like [AFAR's TAME Trial](https://doi.org/10.1016/j.cmet.2016.05.011) work toward composite multi-morbidity and Intrinsic Capacity endpoints.
* **What Must Happen Next:** Regulators must formally qualify **validated surrogate endpoints** (analogous to LDL cholesterol for cardiovascular disease) enabling shorter preventive trials; AI-assisted patient stratification and adaptive trial designs can help reduce trial size and duration `[Engineering Extrapolation]`.
* **AI's Role:** Supporting tool (patient stratification, synthetic control arms, safety signal detection); the primary bottleneck is **policy, economics, and clinical proof**.

---

## 4. Beyond Pharmacology: Radical & Non-Pharmacological Longevity Paths

Most longevity discourse assumes we must repair aging from the *inside out* using drugs and genes. A crucial first-principles insight—championed by regenerative biologists like Dr. Jean Hébert—is that **biological repair may hit a ceiling**. Some forms of aging damage (irreversibly mutated genomes, heavily crosslinked extracellular matrices, scar tissue, and dead neural circuits) may be vastly harder to *fix in place* than to **replace outright** with fresh, young parts.

### 1. Xenotransplantation (Genetically Engineered Animal Organs)
* **First-Principles Logic:** Swap a failing aged kidney, heart, or liver for a biologically young organ grown in a gene-edited pig—eliminating donor shortages and bypassing decades of molecular wear.
* **State of the Art (Dec 2026):** Formal FDA-cleared Phase 1/2 human clinical trials are underway `[Established]`. [United Therapeutics](https://pipeline.unither.com/) is recruiting in two Phase 1/2 trials: **EXPAND** ([NCT06878560](https://clinicaltrials.gov/study/NCT06878560), 10-gene-edited *UKidney*) and **EXTEND** ([NCT07224763](https://clinicaltrials.gov/study/NCT07224763), GGTA1-knockout *UThymoKidney* with co-transplanted thymic tissue; first trial patient dosed Nov 2026). Separately, [eGenesis](https://egenesisbio.com/news-media/press-releases/egenesis-and-mass-general-brigham-announce-first-patient-to-surpass-one-year-of-dialysis-independence-following-porcine-kidney-transplant) and Mass General Brigham announced on November 23, 2026 that the first living recipient of **EGEN-2784** (Molly Falco, 58, transplanted Nov 22, 2025 under FDA Expanded Access) surpassed one year of dialysis independence, following eGenesis's September 2025 FDA IND clearance announcement `[Engineering Extrapolation]`.
* **Core Bottlenecks:** Chronic immune rejection without toxic lifelong immunosuppression, cross-species pathogen safety, and Designated Pathogen-Free (DPF) herd scale.
* **Where AI Helps:** Designing multi-gene humanization edits and predicting personalized rejection trajectories from blood proteomics.

### 2. Biofabrication & 3D Bioprinting (Living Tissue Implants & Organs)
* **First-Principles Logic:** Fabricate living replacement tissues from human stem cells to restore lost structural or organ function without relying on deceased donors.
* **State of the Art (Dec 2026):** Biofabricated soft-tissue implants remain preclinical `[Engineering Extrapolation]`. Trade press ([Rousselot/Darling, Aug 2025](https://www.darlingii.com/rousselot/resources/news/2025/08/cellbricks-therapeutics-reaches-key-milestone-using-rousselot-biomaterials)) reported 7-week mouse adipose implants without fibrosis or rejection. On December 9, 2026, [Cellbricks Therapeutics](https://cellbricks-therapeutics.com/cellbricks-reaches-e25-million-in-total-funding-to-advance-living-human-tissue-implants-toward-the-clinic/) announced ~€7M in new funding (~€25M total per company) and a company-reported large-animal pilot study (no species or `n` disclosed) showing blood-vessel formation and MRI-measured blood flow reaching the core at 6 weeks, with fuller data expected around January 2027 and an FDA IND targeted for **mid-2028**. Whole dense solid organs (heart, kidney, liver) remain blocked by two physics problems:
  1. **Micro-vascularization:** Cells die >200 µm from a capillary; printing millions of microscopic, leak-free branching vessels at whole-organ scale remains unsolved `[Open Unknown]`.
  2. **Cell Manufacturing Scale:** A single human liver requires ~100–300 billion matured cells—far beyond cheap bioreactor economics today.
* **Where AI Helps:** Generative vascular topology optimization (fluid-dynamics-aware CAD), closed-loop bioreactor differentiation control, and bio-ink chemistry design.

### 3. Progressive Brain Tissue Replacement (The Ultimate Frontier)
* **First-Principles Logic:** You cannot transplant a whole brain without erasing the person, yet the brain suffers structural aging that drugs struggle to reverse.
* **The "Ship of Theseus" Strategy:** Under Dr. Jean Hébert, ARPA-H launched [FRONT](https://arpa-h.gov/explore-funding/programs/front) (*Functional Repair of Neocortical Tissue*, performer team led by [Sophrosyne Biosciences](https://arpa-h.gov/explore-funding/awards?activity=351), selected May 2026) and posted [BRAINS](https://arpa-h.gov/explore-funding/programs/brains) as an exploratory topic (submissions under review; no awards yet as of Dec 2026) targeting the **hippocampus, amygdala, thalamus, hypothalamus, striatum, cingulate cortex, substantia nigra, brainstem, and cerebellum**. The goal is to grow layered, vascularized precursor neural tissue from adult-derived stem cells and graft it incrementally—relying on neuroplasticity to migrate memories and functions across fresh tissue without breaking continuity of self `[Open Unknown]`.
* **Core Bottlenecks:** Clean functional wiring without seizures or behavioral disruption, surviving immune surveillance in aged brains, and proving cognitive continuity in non-human primates.
* **Where AI Helps:** Mapping high-resolution connectomes before/after grafting, optimizing multi-cell-type differentiation recipes, and guiding robotic microsurgery.

### 4. Nanomedicine, Molecular Repair & Neural Interfaces
* **Targeted Nanodevices & DNA Origami:** Programmable DNA/protein nanostructures and smart nanoparticles designed to physically cleave extracellular crosslinks, clear arterial plaques, or release drugs only when sensing specific aging biomarkers `[Engineering Extrapolation to Open Unknown]`.
* **Bio-Electronic & Neural Prosthetics:** High-bandwidth Brain-Computer Interfaces (BCIs) and implantable bio-electronics compensate for sensory, motor, and cognitive decline while biological replacement matures.
* **Where AI Helps:** *De novo* design of self-assembling DNA/protein cages, real-time neural decoding, and closed-loop physiological control.

> [!TIP]
> **Strategic Takeaway on Radical Paths:** Pharmacology and replacement are **complementary, not competing**. Molecular/AI therapeutics will likely arrive first to slow aging and rejuvenate accessible systems (blood, immune system, liver, metabolism)—while xenotransplantation, bioprinting, and progressive tissue replacement tackle the structural "hardware wear" that pills and genes may never fully undo.

---

## 5. Critical Path, True Bottlenecks & Staged Roadmap

Even if tomorrow we woke up with a vastly more capable frontier AI, **five true rate-limiting bottlenecks** would still govern human longevity progress:

1. **Validated Causal Human Biomarkers** (breaking the multi-decade clinical feedback loop).
2. **Primary Aged Human Perturbational Data** (moving beyond cancer cell lines).
3. **Safe, Re-dosable, Extrahepatic Delivery** (reaching brain, heart, muscle, and vasculature).
4. **Multi-Scale Sim-to-Real Verification** (preventing cancer and organ toxicity).
5. **Extracellular & Structural Rejuvenation** (solving stiffness, fibrosis, and tissue replacement).

### Synthesis Matrix: The Full Longevity Unlock Stack

| Bottleneck Layer | Current Limitation (Dec 2026) | Required AI Unlock | Required Non-AI Unlock | Expected Impact |
| :--- | :--- | :--- | :--- | :--- |
| **Biomarkers & Endpoints** | Clocks mostly correlative; FDA lacks aging endpoints | Causal multi-omic graphs & digital twin control arms | Longitudinal human interventional trials ([PROSPR](https://arpa-h.gov/explore-funding/programs/prospr) 1–3 yr horizon, [XPRIZE](https://www.xprize.org/competitions/healthspan)) | Compresses clinical readout windows from decades to a few years |
| **Biological Data** | Large cancer-line atlases ([Tahoe-100M](https://doi.org/10.1016/j.cell.2026.08.035)), sparse aged human tissues | Active-learning experiment selection & multimodal alignment | Low-cost robotic wet labs running primary aged human organoids & negative-result sharing | Gives virtual cells causal grounding in aged human biology |
| **Multi-Scale Modeling** | Zero-shot single-cell emerging ([VCC 2026](https://virtualcellchallenge.org/)); no whole-body sim | Hybrid biophysical + foundation models across cell → organ → body | Standardized multi-organ chip benchmarks & cross-species calibration | Filters out toxic and ineffective candidates far earlier before clinical entry |
| **Intervention & Delivery** | Phase 1 eye reprogramming ([ER-100](https://clinicaltrials.gov/study/NCT07290244), interim `n=3`); systemic LNPs mostly liver | Generative capsid, lipid, protein & cell-specific genetic switch design | Scalable GMP non-viral manufacturing; ECM-clearing chemistry | Enables safe, repeatable systemic tissue rejuvenation |
| **Radical Replacement** | Phase 1/2 xenokidney trials; soft-tissue bioprinting preclinical | Connectome/vascular CAD, multi-gene edit design, surgical robotics | Capillary micro-vascularization, tolerance w/o immunosuppression, [FRONT](https://arpa-h.gov/explore-funding/programs/front)/[BRAINS](https://arpa-h.gov/explore-funding/programs/brains) primate proof | Bypasses theoretical ceilings of molecular repair |

### Realistic Staged Roadmap *(synced with `data/roadmap.json`)*

```mermaid
flowchart TD
    S1["Phase 1: Near-Term (2027-2030)<br/>Fast Feedback & Localized Organs"] --> S2["Phase 2: Medium-Term (2030-2035)<br/>Systemic Delivery & Multi-Target Maintenance"]
    S2 --> S3["Phase 3: Long-Term (2035+)<br/>Comprehensive Reset & Structural Replacement"]
```

- **Near-Term (2027–2030):** Phase 1/2 readouts from localized partial reprogramming (optic neuropathy ER-100, liver mRNA, localized tissues), first veterinary longevity conditional approval decisions ([Loyal LOY-002](https://loyal.com/posts/loy-002-tas)), first regulatory approval decisions for gene-edited xenokidneys, early perturbational single-cell atlases of primary aged human organoids, and operational clinical readouts from [ARPA-H PROSPR](https://arpa-h.gov/explore-funding/programs/prospr) and [XPRIZE Healthspan](https://www.xprize.org/competitions/healthspan) finalists. `[Engineering Extrapolation]`
- **Medium-Term (2030–2035):** Re-dosable extrahepatic non-viral delivery reliably reaching muscle, immune cells, vasculature, and brain; regulatory qualification of validated multi-morbidity or Intrinsic Capacity surrogate endpoints; AI-guided multi-target regimens tailored to organ-specific proteomic aging profiles; first meaningful human healthspan extensions demonstrated in controlled clinical trials (magnitude remains unproven with no human base rate yet). `[Open Unknown]`
- **Long-Term (2035+):** Hybrid biophysical + foundation-model whole-body physiological simulators predicting multi-year organ safety, safe enzymatic or nanoscale ECM remodeling, vascularized biofabricated solid organs, and clinically proven progressive neural tissue repair (descendants of [FRONT](https://arpa-h.gov/explore-funding/programs/front)/[BRAINS](https://arpa-h.gov/explore-funding/initiatives-and-sprints/brains)). `[Open Unknown]`

---

## 6. Five Common Traps & Misconceptions

> [!WARNING]
> 1. **The "AlphaFold Fallacy":** Assuming static protein structure breakthroughs automatically generalize to dynamic, multi-scale whole-organism aging.
> 2. **Confusing Biobank Correlation for Causation:** Perturbing a blood protein correlated with mortality often fails—or harms—if that protein was the body's *protective response* to damage.
> 3. **Overfitting to Mice and Cancer Cells:** Rejuvenating immortalized cell lines in dishes or extending short-lived inbred mouse lifespans rarely translates directly to genetically diverse humans.
> 4. **Ignoring the "Delivery Tax" and Cancer Tightrope:** A >50× increase in reprogramming-marker expression *in vitro* ([GPT-4b micro](https://openai.com/index/accelerating-life-sciences-research-with-retro-biosciences/)) is a major protein-engineering milestone—not a ready-made human therapy. Delivering factors selectively into aged organs without triggering tumors is substantially harder.
> 5. **Underestimating Hardware Outside the Cell:** Perfect intracellular rejuvenation still leaves stiffened arteries, calcified valves, fibrotic scars, and extracellular debris unless paired with ECM repair or tissue replacement.

---

## 7. Living Source Registry & Watchlist

*Synced with `data/entries.json` (single source of truth). Weekly updates keep §7 and §8 aligned with the JSON files without rewriting §1–§6.*

### A. Virtual Cells, Models & Open Datasets

| Resource / Effort | Type | Epistemic | Direct Link(s) | Status (Dec 2026) | Key Takeaway |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Tahoe-100M & Arc Virtual Cell Atlas** | Dataset / Benchmark | `Established` | [Cell 2026](https://doi.org/10.1016/j.cell.2026.08.035) · [bioRxiv 2025](https://doi.org/10.1101/2025.02.20.639398) · [scBaseCount](https://doi.org/10.1101/2025.02.27.640494) · [GitHub](https://github.com/ArcInstitute/arc-virtual-cell-atlas) | Published (Cell Sep 2026 · open dataset) | 100M single cells across 379 drugs (~1,100 drug–dose conditions) in 50 cancer lines |
| **Arc Virtual Cell Challenge (2025–2026)** | Dataset / Benchmark | `Engineering Extrapolation` | [Arc 2026 Wrap-Up](https://arcinstitute.org/news/virtual-cell-challenge-2026-wrap-up) · [Cell 2026](https://doi.org/10.1016/j.cell.2026.08.004) · [GitHub](https://github.com/ArcInstitute/arc-virtual-cell-atlas/tree/main/virtual-cell-challenge) | Annual benchmark (Cell Sep 2026) | Zero-shot CRISPRi knockdown prediction across 6 lines (3 held out); 1st BioInsight/Illumina (CellularAI, 0.440), 2nd FlowState, 3rd X-team/Xaira |
| **CZI `cz-benchmarks`** | Dataset / Benchmark | `Engineering Extrapolation` | [Tasks API Docs](https://chanzuckerberg.github.io/cz-benchmarks/autoapi/czbenchmarks/tasks/index.html) · [GitHub](https://github.com/chanzuckerberg/cz-benchmarks) | Alpha open-source benchmark suite (v0.15.1) | Alpha suite standardizing 8 cellular model evaluation task families |
| **Evo 2 Genomic Foundation Model** | Model / Paper | `Established` | [Nature 2026](https://doi.org/10.1038/s41586-026-10176-5) · [GitHub](https://github.com/ArcInstitute/evo2) | Published (Nature 2026 · open weights) | DNA language model across all domains of life, with downstream RNA/protein effect predictions |
| **Boltz-2 (Structure & Binding Affinity)** | Model / Paper | `Engineering Extrapolation` | [GitHub](https://github.com/jwohlwend/boltz) · [bioRxiv Preprint](https://doi.org/10.1101/2025.06.14.659707) | Preprint (bioRxiv Jun 2025 · open source) | Joint 3D complex + binding affinity (~1,000× faster than FEP) |
| **Isomorphic Labs** | Clinical / Biotech | `Engineering Extrapolation` | [AlphaFold 3 Article](https://www.isomorphiclabs.com/articles/alphafold-3-predicts-the-structure-and-interactions-of-all-of-lifes-molecules) · [News](https://www.isomorphiclabs.com/news) | Commercial platform (preclinical) | Co-developed AlphaFold 3 with Google DeepMind for joint biomolecular interaction prediction |
| **OpenAI + Retro (GPT-4b micro)** | Model / Paper | `Engineering Extrapolation` | [OpenAI Publication](https://openai.com/index/accelerating-life-sciences-research-with-retro-biosciences/) · [Retro Science](https://www.retro.bio/science) | In vitro (Aug 2025) | RetroSOX/RetroKLF (>100 aa avg divergence) achieving >50× increase in expressing stem cell reprogramming markers & lower $\gamma$-H2AX markers *in vitro* |

### B. Biomarkers, Clocks & Clinical Endpoints

| Resource / Effort | Type | Epistemic | Direct Link(s) | Status (Dec 2026) | Key Takeaway |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Wyss-Coray Organ Aging Clocks** | Model / Paper | `Established` | [Nature 2023](https://doi.org/10.1038/s41586-023-06802-1) · [Nature Medicine 2025](https://doi.org/10.1038/s41591-025-03798-1) | Peer-reviewed (Nature 2023 · Nat Med 2025) | Nearly 20% show strongly accelerated aging in one organ & ~2% multi-organ (Nature 2023); UK Biobank `n=44,498`, 11 organs, AD HR ~3.1 (Nat Med 2025) |
| **Biomarkers of Aging Consortium & ComputAgeBench** | Dataset / Benchmark | `Engineering Extrapolation` | [ComputAgeBench Preprint](https://doi.org/10.1101/2024.06.06.597715) · [BOA Challenge](https://www.agingconsortium.org/challenge) · [GitHub](https://github.com/ComputationalAgingLab/ComputAge) | Active challenge & DNAm benchmark | Consortium runs aging-biomarker challenges; ComputationalAgingLab's ComputAgeBench benchmarks DNA methylation clocks |
| **ARPA-H PROSPR** | Federal Program / Prize | `Established` | [Feb 2026 Award PR](https://arpa-h.gov/news-and-events/research-teams-add-more-healthy-years-americans-lives-they-age) · [Program Page](https://arpa-h.gov/explore-funding/programs/prospr) | Funded (up to \$144M · 7 teams) | Up to \$144M over 5 yrs (milestone-contingent) across 7 teams developing 1–3 yr healthspan clinical trial designs |
| **XPRIZE Healthspan** | Federal Program / Prize | `Established` | [Competition Page](https://www.xprize.org/competitions/healthspan) · [Aug 2026 Finalists](https://www.xprize.org/news/20-healthspan-finalist-teams-advance-in-the-race-to-extend-healthy-aging) | Active competition (\$101M · 20 finalists) | \$101M competition (2023–2030) with 20 finalists targeting ≥10-year restoration in ages 50–80 (human outcome remains open) |
| **AFAR TAME Trial Blueprint** | Federal Program / Prize | `Engineering Extrapolation` | [Cell Metabolism 2016 DOI](https://doi.org/10.1016/j.cmet.2016.05.011) · [AFAR TAME Page](https://www.afar.org/tame-trial) | Proposed trial blueprint | Proposed composite multi-morbidity clinical endpoint blueprint using metformin (Barzilai et al., 2016) |

### C. Self-Driving Labs, Delivery & Longevity Biotechs

| Resource / Effort | Type | Epistemic | Direct Link(s) | Status (Dec 2026) | Key Takeaway |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Lila Sciences** | Self-Driving Lab / Delivery | `Engineering Extrapolation` | [Lila News](https://www.lila.ai/news) · [Seed Coverage](https://www.latitudemedia.com/news/this-superintelligence-platform-just-raised-200m-in-seed-funding/) · [Amazon Dec 1 PR](https://press.aboutamazon.com/2026/12/amazon-launches-discovery-labs-to-find-new-materials-faster) | \$550M raised (\$200M seed + \$350M Series A) | Autonomous labs (\$550M total); Dec 1, 2026 Amazon Discovery Labs is a materials-discovery partnership |
| **FutureHouse (Robin)** | Self-Driving Lab / Delivery | `Engineering Extrapolation` | [Nature 2026 DOI](https://doi.org/10.1038/s41586-026-10652-y) · [Robin Post](https://www.futurehouse.org/research/demonstrating-end-to-end-scientific-discovery-with-robin-a-multi-agent-system) · [GitHub](https://github.com/Future-House/robin) | Published (Nature May 2026 · preclinical) | Orchestrates Crow, Falcon & Finch; identified ripasudil for dry AMD + proposed KL001 circadian mechanism (human-run wet lab) |
| **Life Biosciences (ER-100)** | Clinical / Biotech | `Engineering Extrapolation` | [NCT07290244](https://clinicaltrials.gov/study/NCT07290244) · [Oct 2026 PR](https://www.lifebiosciences.com/life-biosciences-announces-first-in-human-data-from-ongoing-phase-1-trial-evaluating-er-100-in-optic-neuropathies/) · [Jun 2026 Dosed PR](https://www.lifebiosciences.com/life-biosciences-announces-first-patient-dosed-in-phase-1-trial-of-er-100-for-optic-neuropathies/) | Phase 1 · interim `n=3` | Phase 1 intravitreal inducible OSK (without c-Myc); Oct 8, 2026 Day 56 well-tolerated in `n=3` OAG, visual-field signal in 2/3 |
| **NewLimit** | Clinical / Biotech | `Engineering Extrapolation` | [Series C Post](https://blog.newlimit.com/p/newlimit-raises-435m-led-by-founders) · [STAT News](https://www.statnews.com/2026/06/02/longevity-startup-newlimit-announces-435-million-clinical-trial-financing/) · [Oct 2025 Round](https://blog.newlimit.com/p/newlimit-has-raised-an-additional) | Preclinical · \$435M Series C (Jun 2026) | Epigenetic reprogramming targeting aged human liver cells (first trial planned 2027); \$435M Series C (~\$3.1B valuation) |
| **Retro Biosciences** | Clinical / Biotech | `Engineering Extrapolation` | [May 2026 Fundraise Post](https://www.retro.bio/blog/fundraise-2026) · [ACTRN12625001309486](https://www.anzctr.org.au/Trial/Registration/TrialReview.aspx?ACTRN=12625001309486) · [Science](https://www.retro.bio/science) | Phase 1 Australia (RTR242) · \$1.8B pre-money | Oral autophagy candidate RTR242 in Phase 1 in Australia; May 22, 2026 initial close at \$1.8B pre-money valuation |
| **Altos Labs** | Clinical / Biotech | `Open Unknown` | [Jan 2022 Launch PR](https://www.prnewswire.com/news-releases/altos-labs-launches-with-the-goal-to-transform-medicine-through-cellular-rejuvenation-programming-301463541.html) · [ClinicalTrials Search](https://clinicaltrials.gov/search?spons=Altos+Labs) | Preclinical (\$3B launch funding) | Launched Jan 2022 with \$3B for cellular rejuvenation programming; 0 ClinicalTrials.gov trials as of Dec 9, 2026 |
| **Loyal (LOY-002)** | Clinical / Biotech | `Established` | [dvm360 Press](https://www.dvm360.com/view/lifespan-extension-drug-in-development-for-senior-dogs-reaches-a-new-milestone) · [Jan 2026 TAS Post](https://loyal.com/posts/loy-002-tas) · [STAY Study](https://loyal.com/clinical-trials) | FDA CVM RXE + TAS accepted | FDA CVM accepted RXE & TAS (Jan 2026, corroborated by dvm360); 1,300-dog STAY study across 70 practices |
| **Engineered CNS AAV Capsids (Dyno & Apertura)** | Self-Driving Lab / Delivery | `Engineering Extrapolation` | [Dyno Gene Delivery](https://www.dynotx.com/gene-delivery) · [Dyno Approach](https://www.dynotx.com/approach) · [Apertura GTX](https://aperturagtx.com/) | Preclinical (partnered platform) | Dyno ML-guided partnered AAV capsids (2026 BBB capsids Dyno-9zh, Dyno-yp2); Apertura TfR1-targeting CNS capsids |

### D. Radical & Non-Pharmacological Paths

| Resource / Effort | Type | Epistemic | Direct Link(s) | Status (Dec 2026) | Key Takeaway |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **United Therapeutics (EXPAND & EXTEND)** | Radical Replacement | `Established` | [EXPAND NCT06878560](https://clinicaltrials.gov/study/NCT06878560) · [EXTEND NCT07224763](https://clinicaltrials.gov/study/NCT07224763) · [Pipeline](https://pipeline.unither.com/) | Phase 1/2 clinical trials (EXPAND & EXTEND) | Two FDA-cleared Phase 1/2 ESRD trials: 10-gene-edited UKidney & GGTA1 KO UThymoKidney (with thymic tissue) |
| **eGenesis (EGEN-2784)** | Radical Replacement | `Engineering Extrapolation` | [Nov 23, 2026 >1 Yr PR](https://egenesisbio.com/news-media/press-releases/egenesis-and-mass-general-brigham-announce-first-patient-to-surpass-one-year-of-dialysis-independence-following-porcine-kidney-transplant) · [Sep 2025 IND PR](https://egenesisbio.com/news-media/press-releases/egenesis-announces-ind-clearance-for-egen-2784-in-kidney-transplant-and-landmark-patient-updates-in-ongoing-expanded-access-study) | IND cleared (company PR) · >1 yr expanded-access case | Nov 23, 2026 MGH/eGenesis: first recipient >1 yr dialysis-free (Molly Falco, 58); Sep 2025 IND PR (no public kidney NCT record yet) |
| **Cellbricks Therapeutics (CBX-101)** | Radical Replacement | `Engineering Extrapolation` | [Dec 9, 2026 PR](https://cellbricks-therapeutics.com/cellbricks-reaches-e25-million-in-total-funding-to-advance-living-human-tissue-implants-toward-the-clinic/) · [Aug 2025 Mouse Press](https://www.darlingii.com/rousselot/resources/news/2025/08/cellbricks-therapeutics-reaches-key-milestone-using-rousselot-biomaterials) · [Mar 25, 2026 PR](https://cellbricks-therapeutics.com/cellbricks-therapeutics-raises-e10-million-new-capital-to-move-living-tissue-implants-toward-the-clinic/) | Preclinical (small-animal data 2025; large-animal pilot company-reported) | 7-wk mouse press (Aug 2025); Dec 9, 2026 PR: ~€25M total per company, 6-wk MRI flow in large-animal pilot (no species/n; Jan 2027 data expected), IND mid-2028 |
| **ARPA-H FRONT & BRAINS** | Federal Program / Prize | `Open Unknown` | [ARPA-H FRONT](https://arpa-h.gov/explore-funding/programs/front) · [FRONT Awardee](https://arpa-h.gov/explore-funding/awards?activity=351) · [ARPA-H BRAINS](https://arpa-h.gov/explore-funding/programs/brains) | FRONT active · BRAINS exploratory (no awards yet) | FRONT performer team led by Sophrosyne Biosciences (May 2026); BRAINS exploratory topic targets 9 deep brain regions |

---

## 8. Research Log & Update Template

*Synced with `data/log.json`. Weekly updates append here and in `data/log.json`; see `UPDATE_REPORT.md` for full run verification details.*

### Changelog
| Date | Run Type | Event / Summary | Bottleneck Layers |
| :--- | :--- | :--- | :--- |
| **2026-12-09** | `baseline-correction` | Phase A.1 source-hygiene & viewer clean-up: replaced bare domain-root keyFacts with specific primary pages, corrected FutureHouse Robin (Crow/Falcon/Finch, ripasudil, *Nature* DOI), aligned UT EXPAND/EXTEND to Phase 1/2 ClinicalTrials.gov records, restored eGenesis >1 yr dialysis-free milestone & demoted pending kidney NCT record, promoted XPRIZE Healthspan to `Established` as existence fact, settled Cellbricks 2025 mouse vs. Dec 2026 company pilot reporting, and fixed 9 viewer bugs. | All Layers |
| **2026-12-09** | `baseline-correction` | Phase A architecture upgrade: moved tracked data into `data/*.json`, added structured `keyFacts` & append-only `history` to all 24 entries, and applied initial independent audit corrections. | All Layers |
| **2026-12-08** | `initial-baseline` | Initial 24 anchor entries compiled across causal aging biomarkers, perturbational datasets, virtual cell models, reprogramming/delivery, clinical frameworks, and radical replacement paths. | All Layers |
