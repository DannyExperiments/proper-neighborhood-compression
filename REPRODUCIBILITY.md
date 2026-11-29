# Reproduce the checks

From the repository root, with standard-library Python 3, run

    python3 -IB verification/source/check.py
    python3 -IB verification/independent_decoder.py

The first script enumerates all labeled five-vertex graphs and all sample masks for every candidate center. The second uses the same encoder, serializes instructions into a bounded bit string, and reconstructs with an independently implemented packed-list decoder on all six-vertex graphs. It tests three masks per center, which can coincide; it does not enumerate all six-vertex samples. [First output](receipts/submitted-replay.txt) · [Second output](receipts/exact-replay.txt)

The finite test routines exercise valid compressed messages. The proof specifies a fixed genuine closed neighborhood as the fallback on malformed input. From formalization/ with the pinned Lean toolchain, run

    lean -DwarningAsError=true Residual.lean

See the [axiom output](receipts/lean-axioms.txt), [PDF build](paper/BUILD.md), and [figure instructions](figures/README.md).
