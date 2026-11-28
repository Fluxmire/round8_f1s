# Image to Three.js miner

Generates a Three.js module for a prompt image through the competition witness: drafts, selection, rewrites against
renders and a final pick, within the per-prompt budget. Every module is centered on the origin and scaled uniformly to
fit the unit cube.

Entry point: `main.py` -> `async generate(image, seed, witness) -> str | None`. The plan is `ACTIVE_PLAN` in
`miner404/versions.py`.

## Live run

```sh
uv venv --python 3.13 .venv-live
uv pip install --python .venv-live/bin/python -r requirements.txt
git clone --branch miner-runtime-v0.1.5 --depth 1 https://github.com/404-Repo/404-gen-subnet.git ../404-sdk
```

Create `witness.json` next to `main.py`, with `witness_url` set to `https://witness.subnet404.xyz` and
`proof_parameters` set to the absolute path of `404-sdk/witness-server/verifier/params`. Then:

```sh
.venv-live/bin/python main.py --prompts prompts.txt --seed PUBLISHED_SEED --wallet-name NAME --wallet-hotkey HOTKEY
```

## Credits

The pipeline is a fork of [TiltGilt/VertexLoom](https://github.com/TiltGilt/VertexLoom) at 2385ec1, itself built on
taohunter251/lark-ridge, SmoothTight/newvictor, Rabbit692/sedge-hollow and research-somthing-t/lumen-kit.

A budget reserve setting is adapted from the public round-5 submissions taohunter251/knot-stack and
bottleneck-earbud/plover-gate.

`miner404/patch.py` and the SEARCH/REPLACE edit format come from kaito0311/3d-gen-sub (MIT License, see `NOTICE.md`).

The step schedule (one lineage, gpt-6-astra on steps 2, 5 and 7, a detail line on the late steps) follows the public
round-7 submission Olauge-Secret/whimbrel-carr-dub; it is reimplemented here, no file of it is copied.

## Changes from forge3d-4@646cfce6
- **One lineage, thirteen judged steps** (`versions.py`): the merged best draft is rewritten through all thirteen steps,
  each rewrite kept only if the gate prefers it; the last two steps are search/replace patches. Step 1 runs on Sol xhigh.
- **Detail line on steps 6-13** (`prompts.DETAIL_NUDGE`, `Step.nudge`): each of these rewrites first compares the photo with
  the current model for small visible details the model omits or renders too simply, adds or sharpens the most noticeable,
  and leaves shape, proportions, pose and colours alone.
- **gpt-6-astra high on steps 2, 5 and 7** (Sol xhigh as fallback), Sol max on step 6. The budget planner (`fit_rest`) moves
  Astra steps to Sol xhigh, the last one first, whenever the rest of the chain would not fit.
- **Gate notes on every step** (`info=('gate',)`), `keep_dark=True` (a part that looks dark in the grid is not lightened),
  draft critique on Sol high.
- **Budget**: `SAFETY` 0.03; no credits held back for an end stage; step gate on Sol medium / 4,096 output tokens. Each call
  is admitted against its full worst case, a call the budget guard refuses is skipped instead of failing the prompt, and an
  unusable provider reply is counted as a spent call at its worst case.
- **`miner404/powsafe.py`**: `-x ** 2` (a SyntaxError in JavaScript) is rewritten as `-(x ** 2)` before the module is
  rendered and stored. Only parentheses are added, only outside strings and comments, and only where the sign is unary.
- **No pipeline rotation**: the stand-up pose and the yaw search are removed. Any turn of the object is written by the model.
- **Uniform scale only**: a module whose main group is scaled unevenly is sent back for repair (then made uniform), and the
  final module is made uniform.

In the code but switched off (one line each): a named-defect patch on the last step (add `'named'` to its `info`), a
rejected-change note (`REJECTED_KEPT`), a shrink guard (`SHRINK_FLOOR`), a rejection-streak cap (`STREAK_CAP`).

The pipeline writes no geometry, pose, scale, colour, material or light itself: every change acts on what the model is
asked to write or on which of the model's modules is kept. Models: gpt-6.1-sol and gpt-6-astra (both on `pricing.json`).
