# Supporting Lean lemmas

Using Lean 4.30.0 and its standard library, Residual.lean proves that two packed centers identified by membership of the same negative in pairwise-disjoint residuals must coincide. A second lemma turns the bound on the number of distinct negative transmissions and the final capacity bound into the label bound. The manuscript derives those hypotheses and supplies the remaining graph and decoding arguments.

    lean -DwarningAsError=true Residual.lean

[Checked axioms](../receipts/lean-axioms.txt)
