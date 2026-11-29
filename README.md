# Proper sample compression for closed neighborhoods in degenerate graphs

[![Repository verification](https://github.com/DannyExperiments/proper-neighborhood-compression/actions/workflows/verify.yml/badge.svg)](https://github.com/DannyExperiments/proper-neighborhood-compression/actions/workflows/verify.yml)
[![Exact encoder and decoder replay](https://github.com/DannyExperiments/proper-neighborhood-compression/actions/workflows/diagnostics.yml/badge.svg)](https://github.com/DannyExperiments/proper-neighborhood-compression/actions/workflows/diagnostics.yml)
[![Partial Lean verification](https://github.com/DannyExperiments/proper-neighborhood-compression/actions/workflows/lean.yml/badge.svg)](https://github.com/DannyExperiments/proper-neighborhood-compression/actions/workflows/lean.yml)
[![PDF build](https://github.com/DannyExperiments/proper-neighborhood-compression/actions/workflows/pdf.yml/badge.svg)](https://github.com/DannyExperiments/proper-neighborhood-compression/actions/workflows/pdf.yml)
[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24641283-blue)](https://doi.org/10.5281/zenodo.24641283)

Some vertices of a known graph have been labeled according to whether they lie in one unknown closed neighborhood. How few labels must the sender keep for the receiver to recover an actual neighborhood that fits every original label?

**If the graph has degeneracy at most $t$, at most $t+1$ labeled sample vertices suffice, together with $O((t+1)\log(t+2))$ auxiliary bits.** Both encoding and reconstruction take polynomial time. This answers the bounded-size question of Bourneuf, Hodor, Micek and Rambaud. A linear bound on the combined number of examples and bits remains open. [Paper (PDF)](paper/main.pdf) · [LaTeX](paper/main.tex) · [Complete proof](proof/PROOF.md) · [Question 5, p. 25](https://arxiv.org/pdf/2604.02949v1#page=25)

## Explore the proof in 3D

![A labeled example of proper neighborhood reconstruction](figures/guide.gif)

The sender and receiver know the whole graph. They recreate the same ordered list of possible centers from the vertices already inferred. A sampled negative identifies a blocked center, and a small index can tell the receiver which new vertex to add. [Illustrated guide](figures/README.md) · [Offline interactive viewer](figures/explore.html)

## How a negative witness pays for a step

Orient the graph so that each vertex has at most $t$ outgoing neighbors. One positive vertex can immediately name the hidden center when that center is itself or one of its outneighbors. Otherwise every positive belongs to the center’s outgoing neighborhood. Store them all and use them as the initial core.

For each eligible center, delete the shared core from its outgoing neighborhood, including the center itself in that outgoing neighborhood. Greedily pack disjoint, nonempty remainders. A negative inside a packed remainder identifies exactly one center. A negative outside that center’s outgoing neighborhood names it by an outgoing edge of its own. This permits a receiver to decode the first consistent center as the successor of a blocked predecessor. If every packed center is blocked, maximality identifies a remainder meeting the hidden center’s remainder. The sender tells the receiver which new vertex to infer there. With every such step the core grows inside a set of size at most $t+1$. [Proof, including the terminal witness count](proof/PROOF.md)

## What was checked

The supplied exact replay checks 163,840 cases on five vertices. A separately implemented bit-string decoder checks 589,824 round trips on all 32,768 six-vertex labeled graphs, taking three sample masks per center. Lean proves that pairwise-disjoint residuals identify a packed representative uniquely and that the two capacity inequalities imply the stored-label bound. The general compression theorem is proved in the manuscript. [Reproducibility](REPRODUCIBILITY.md) · [Claim matrix](CLAIMS_EVIDENCE_MATRIX.md) · [Literature review](audits/PRIORITY.md) · [AI assistance](AI_DISCLOSURE.md)
