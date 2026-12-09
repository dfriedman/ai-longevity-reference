# From Bits to Biology: AI & Longevity — First-Principles Living Reference

A personal first-principles tracking dashboard and living reference on where AI meets human longevity—answering one question each week: **What changed this week, and did it move any bottleneck?**

## View the Reference
- **Interactive Explorer (Live Site):** https://dfriedman.github.io/ai-longevity-reference/
- **Full Narrative Primer (Markdown):** [ai_longevity_first_principles_primer.md](./ai_longevity_first_principles_primer.md)
- **Latest Run Verification Report:** [UPDATE_REPORT.md](./UPDATE_REPORT.md)
- **Editorial Spec & Verification Checklist:** [UPDATE_SPEC.md](./UPDATE_SPEC.md)

## Architecture
- `data/entries.json` — Single source of truth for tracked entries, including sourced `keyFacts` and append-only `history`.
- `data/log.json` — Dated changelog powering the "What Changed" view and the header `Last Updated` timestamp.
- `data/roadmap.json` — Staged 2027–2035+ horizon roadmap.
- `index.html` — Zero-dependency standalone viewer that fetches `data/*.json` directly on GitHub Pages with input sanitization, full search (including trial IDs and DOIs), accessibility support, and local browser-saved custom entries.
- `ai_longevity_first_principles_primer.md` — Narrative essay (§1–§6 edited only with owner approval; §7–§8 synced weekly with `data/*.json`).
