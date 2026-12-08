[![make.fun · u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![rank](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/Xutep/makefun-u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/rank.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![reward](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/Xutep/makefun-u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/reward.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)

# Scene-Locked: The Milo Animation Formula

Entry for the make.fun bounty [Scene-Locked: The Milo Animation Formula](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d) ($2, 3 places paid).

`main.py` (stdlib only, deterministic) writes a 994-character formula for AI animation video of **Milo the Orange Cat and the Rain Lantern** to `/output/entry.txt`:

- **LOCK** — the same cat pasted verbatim into every scene prompt: orange tabby, head:body 1:1.4, amber eyes, white chest patch, striped tail tip, round paper lantern with amber glow `#FFB347`.
- **TEMPLATE** — `[LOCK] + Scene + Camera + Light + Sound + Motion` for every shot.
- **WORKFLOW** — character sheet (seed 42), keyframes (CFG 7, 30 steps), image-to-video 24fps 5s/scene, upscale 1080p, teal/amber grade, locked sound stems (rain −18dB, lantern hum 220Hz −24dB, piano C-major), drift-reject rule.
- **SCENES** — S1 rainy street → S2 lantern found → S3 Milo lifts the lantern → S4 lantern lights the path home.
- **TOOLS** — Midjourney v7, Runway Gen-4, Topaz, DaVinci Resolve.

Run it:

```sh
python3 main.py   # writes /output/entry.txt (994 chars, UTF-8)
```

License: MIT.
