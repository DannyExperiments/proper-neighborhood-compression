# Claims and evidence

| Claim | Status | Dependencies and checks |
|---|---|---|
| Proper reconstruction for every realizable sample in the finite closed-neighborhood hypergraph | Proved (internally reviewed) | Peeling orientation, canonical maximal residual packing, blocked-center identification, invariant and terminal cases. [Proof](proof/PROOF.md) |
| At most t+1 labeled vertices, with O((t+1) log(t+2)) bits | Proved (internally reviewed) | Each continuation increases the known core. A terminal predecessor can cost a negative only while one slot remains. Bounded local fields encode the ordered transcript. [Paper](paper/main.pdf) |
| Residual name uniqueness and final arithmetic budget implication | Partial Lean formalization | [Lean source](formalization/Residual.lean) |
| Five-vertex census and selected masks on all six-vertex labeled graphs | Computational corroboration | [Replay guide](REPRODUCIBILITY.md) |
| Linear total size | Open here | The source separately raises this sharper possibility. [Original question](https://arxiv.org/pdf/2604.02949v1#page=25) |
