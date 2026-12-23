# Distributions and cycles extending He's solution of Pain's modular Ackermann Conjecture 2.5

**Authors:** Haobo Ma, Wenlin Zhang

We extend He's capping argument (10 December 2026, indexed abstract) for Pain's Conjecture 2.5 (arXiv:2603.25677v2, §2.3, p. 4) to compute the output and first hitting time distributions at depth m ≥ 3 modulo 2^k for k ≥ 3. He's threshold formula and Pain's depth-three calculation (Theorem 2.3) give the sharp common threshold k − 3. For arbitrary moduli, nested row images give a cycle bound and show that total variation distance from uniform cannot decrease with depth.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25523229](https://doi.org/10.5281/zenodo.25523229)
- Concept DOI: [https://doi.org/10.5281/zenodo.25523228](https://doi.org/10.5281/zenodo.25523228)
- License: CC-BY-4.0
- Version: 3
- Mathesis record: [pain-modular-ackermann-conjecture-2-5](https://mathesis-omega-research.apps.chrono-ai.fun/papers/pain-modular-ackermann-conjecture-2-5?version=3)

## How to cite

Haobo Ma, Wenlin Zhang (2026). Distributions and cycles extending He's solution of Pain's modular Ackermann Conjecture 2.5. Mathesis, version 3. https://doi.org/10.5281/zenodo.25523229

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/cc2b9d7054213d280c967d4c387cc952d62b2318/D5/S3/Arith/Congruence/PainAckermann.lean) | No public receipt |
| Corollary (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/cc2b9d7054213d280c967d4c387cc952d62b2318/D5/S3/Arith/Congruence/PainAckermann.lean) | No public receipt |
| Corollary (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/cc2b9d7054213d280c967d4c387cc952d62b2318/D5/S3/Arith/Congruence/PainAckermann.lean) | No public receipt |
| Corollary (s4) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/cc2b9d7054213d280c967d4c387cc952d62b2318/D5/S3/Arith/Congruence/PainAckermann.lean) | No public receipt |
| Theorem (s5) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/cc2b9d7054213d280c967d4c387cc952d62b2318/D5/S3/Arith/Congruence/PainAckermann.lean) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
