# 1000 × 8-Second ASMR Video Prompts

A ready-to-shoot library of **1000 unique, physics-accurate prompts** for 8-second satisfying/ASMR videos (built for Higgsfield's web UI, works with any text-to-video model). Every video has its own folder containing the generation prompt and paste-ready upload metadata for **YouTube Shorts, Instagram Reels, and Facebook Reels**.

## Categories (100 videos each)

| # Range | Folder | Concept |
|---|---|---|
| 0001–0100 | `glass-cutting/` | Knives slicing glass/crystal fruit — cracks, shards, refraction |
| 0101–0200 | `kinetic-sand/` | Slicing, stamping, scooping kinetic sand — layered crumbles |
| 0201–0300 | `soap/` | Soap curls, cube grids, ribbons, flakes |
| 0301–0400 | `wax/` | Molten wax pours, drips, and seal stamps |
| 0401–0500 | `honey-pour/` | Honey, syrup, caramel — rope-coil and ribbon-fold physics |
| 0501–0600 | `slime/` | Slime and jelly — stretches, pokes, pops, wobbles |
| 0601–0700 | `ice-melt/` | Melting and cracking ice — rivulets, steam, fracture webs |
| 0701–0800 | `hydraulic-press/` | Press vs. objects — each material deforms correctly |
| 0801–0900 | `crystal-foods/` | Geode/crystal foods sliced open — faceted reveals |
| 0901–1000 | `macro-crunch/` | Brittle things breaking in extreme macro — crème brûlée, frost, meringue |

## How to use (Higgsfield free-trial day workflow)

1. **Browse** `index.csv` or a category folder and pick a video.
2. **Copy** the contents of its `prompt.txt` into Higgsfield's video generator. Set aspect ratio to **9:16 vertical**, duration **8 seconds**.
3. **Generate 3–5 takes** per prompt — keep the one where the physics look cleanest and the motion completes.
4. **Open** the same folder's `upload-info.md` and copy the matching section when publishing:
   - **YouTube Shorts** — title, description, tags
   - **Instagram Reels** — hook caption + hashtag block
   - **Facebook Reels** — conversational caption + light hashtags
5. Prioritize clips that **loop** (last frame ≈ first frame) — loopability drives rewatches, and rewatches drive reach.

## Tips for the unlimited day

- Batch by category: run 20–30 prompts from one category, then judge which *concept* renders best on the model, and double down there.
- Every prompt already specifies audio ("no music, no voice" + a specific ASMR sound) — if the model's audio is weak, generate silent and add a matching ASMR sound in editing.
- Don't post everything. Pick your top 10–20; quality per post beats volume per day on all three platforms.

## Regenerating / customizing

All 1000 folders are produced by [`generate_prompts.py`](generate_prompts.py) (deterministic, seeded). Physics are kept correct by construction: each material's prompt lines only describe behavior that material actually exhibits (glass fractures, sand crumbles, wax hardens, foam re-inflates), and press audio is bound to material class (soft things never "crack"). Edit the component pools and rerun:

```bash
python3 generate_prompts.py
```

`index.csv` lists every video: id, name, category, folder, YouTube title.
