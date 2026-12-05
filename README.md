# Amazon Ergo — Vision's Benchmark North-Star

Tracking, evaluation notes, and an adoption watch for **Amazon Ergo**, Amazon FMR's
frontier open-weights coding model, from the Vision project.

Ergo is **not** Vision's engine and **not** a teacher — not today. It is the
coding benchmark Vision measures itself against, and this repo is where that
measurement, and the watch for a route that could change its status, lives.

## The model

| | |
|---|---|
| Maker | Amazon FMR |
| Released | December 1, 2026 |
| Architecture | Mixture-of-Experts, 1.1T parameters total / 55B active |
| Context | 1M tokens |
| License | Amazon Ergo Open-Weights License |
| Weights (smallest first) | MXFP4 — 626 GB · MXFP8 — 1.17 TB · BF16 — 2.22 TB |
| Formats | GGUF builds exist (found by the watch, 2026-12-04): the official ggml-org MXFP4 conversion at 622 GB, and community ultra-low quants — the smallest, an IQ2_S build by Firworks, is ~361 GB. The llama.cpp path is technically open; the sizes are not. |

## Vendor-reported benchmarks

Amazon's published figures (vendor-reported, not independently reproduced here):

| Benchmark | Ergo |
|---|---|
| DeepSWE | 74.2% |
| Terminal-Bench 4.0 | 46.2% |
| FrontierSWE v2 | 31.5 |

Machine-readable copy: [`benchmarks.json`](benchmarks.json).

## Why it is not adopted (yet)

Two hard blockers, both verified 2026-12-04:

1. **Size.** The smallest weights are 626 GB in Amazon's own formats, and the
   smallest GGUF anyone has published is ~361 GB — larger than the entire disk
   of the Chromebook-class machine Vision would serve from, and far beyond the
   hosted engine's ~1 GB. GGUF existing is progress; it is not yet a fit.
2. **Access.** Every live route is paid or card-gated: Amazon Bedrock (paid per
   token, AWS signup asks for a card), OpenRouter (paid), Hugging Face
   Inference Providers (forwards to Bedrock, paid). No free tier, no GitHub
   Models listing. Vision's rule is $0 — free means no card as well.

A third caution: the license reportedly restricts reconstructing training data
from the model. Any future teacher use must re-check the license terms first.

## The watch

[`ergo_watch.py`](ergo_watch.py) checks Hugging Face for the changes that would
reopen the adoption question:

- a **GGUF** build or llama.cpp support — *partially satisfied 2026-12-04:
  GGUF builds exist, smallest ~361 GB; still watching for one that fits,*
- a **smaller variant** (distilled / pruned / lower-precision) that fits
  Chromebook-class hardware,
- a **free access route** (free inference tier, GitHub Models, or similar).

If any of those appears, Ergo gets re-evaluated as a Phase 3 teacher candidate
for Vision's own fine-tuned engine — license terms checked first, and the
decision recorded here.

## Status

- **Role:** benchmark north-star on Vision's Academy goal wall.
- **Watch:** active.
- **Adoption:** none. This repo contains no Ergo weights and redistributes
  nothing of Amazon's — it is documentation, benchmark data, and a watch script.

---

*Ergo is a product of Amazon FMR. This is an independent tracking project, not
affiliated with Amazon.*
