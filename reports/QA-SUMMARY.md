# Quality checks

- 100 distinct original/evolution pairs across 10 categories; source hashes checked against retained raw files; 100 per-item ZIP CRC checks, 100 metadata records, 3+ concrete improvements each.
- Actual local Chromium renders of all 100 pairs. Original and evolution standalone previews are separate. Evolved buttons checked for hover/press, visible keyboard focus, 44px target, reduced motion and geometry. Batch 01 local rerender includes geometry/focus/click/reduced motion; batches 02–10 additionally compare computed style signatures for hover/active.
- 20 category × viewport gallery runs (1440×900 and 390×844): 10 items/category, responsive layout, comparison modes, inspect, label editing, background editing, CSS/HTML/JS/full-code copying. Search, favorite persistence, theme switch, hash navigation and individual ZIP downloading verified on both viewports; no JavaScript page errors.
- Manual visual review of actual screenshots for each category and a selected ten-design sampler.
- No external runtime framework needed by evolved buttons. Existing source markup and licensing retained; conversions in per-item metadata.
- Gallery corrections during test: meaningful label-node selection preserving icons; hashchange navigation.
- QA machine-readable results: gallery-qa.json and batch-01.json … batch-10.json; gallery desktop/mobile previews.
