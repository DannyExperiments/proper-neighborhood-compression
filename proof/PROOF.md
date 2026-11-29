# Proper sample compression for closed neighborhoods in degenerate graphs

## Source and exact claim

Romain Bourneuf, Jędrzej Hodor, Piotr Micek and Clément Rambaud,
*Sample compression schemes for balls in structurally sparse graphs*,
[arXiv:2604.02949v1, §9, Question 5, p. 25](https://arxiv.org/pdf/2604.02949v1#page=25).
The question asks whether “every hypergraph of closed neighborhoods in a graph
of degeneracy t admits a proper sample compression scheme” of size bounded solely by t.

**Theorem.** For every nonempty finite simple t-degenerate graph, the
closed-neighborhood hypergraph has a proper sample compression scheme
retaining at most t+1 labeled sample vertices and using
O((t+1) log(t+2)) side bits. Thus the total size in the source's
convention is O((t+1) log(t+2)). The scheme is explicit and polynomial
time. It is not asserted to apply to balls of larger radii.

## Proof

Fix a total order of the vertices and an orientation with outdegree at
most t, obtained by successively removing a minimum-degree remaining
vertex and pointing its edges to the remaining vertices. Both parties
know the graph, the orientation and all fixed orderings. Write
O(v)={v} union the outneighbors of v. A realizable sample consists of
disjoint positive and negative sets P,M. Choose the first center c
in the fixed ordering for which P is contained in N[c] and M misses N[c].

If any p in P satisfies c in O(p), transmit p with the index of c
in the ordered O(p), and decode N[c]. Otherwise each p in P is an
outneighbor of c: c is not p and p does not point to c. Thus
|P|<=t. In this second branch transmit all positives and start both
sides with F=P. The encoder maintains F subset O(c), and thus
F disjoint from M; agreeing with F implies including all P.

At each stage, define candidates to be the v with F subset O(v).
The packing is a deterministic greedy maximal list of candidates
whose residual sets O(v) minus F are nonempty and pairwise disjoint:
scan the fixed order and keep a candidate exactly when its residual
is nonempty and disjoint from those previously kept. Centers and
residual sets are retained in the resulting canonical order.

For any blocked packed center v (meaning N[v] intersects M), it is
possible to identify v with a single negative m in N[v] intersect M
and a short code. If m is in O(v), it is outside F and identifies the
unique packed residual containing m. Otherwise m is an inneighbor
of v, so an index among the outneighbors of m specifies v. A mode
bit distinguishes these two encodings. The corresponding decoder
uses only m, the current F, and the canonical packing.

The compressor applies the following cases, in this order:

1. If O(c)=F, transmit a stop tag and the index of c in F. This
   index exists because c belongs to O(c).
2. Otherwise the current packing is nonempty by maximality. If it
   contains a center consistent with all negatives, consider its
   first such center w. If w is first overall, send a stop-first
   tag. Otherwise the immediately preceding center in the packing
   is blocked. Transmit its blocked-center code and a successor tag.
   The decoder outputs the closed neighborhood of the first center
   or of the indicated successor, respectively. Both answers
   include F and avoid all M.
3. If every packed center is blocked, maximality implies that
   O(c) minus F intersects some packed residual: if c itself is
   packed this holds as well. Choose an intersection point a and a
   center v witnessing it. Send a continue tag, the blocked-center
   code for v, and the index of a in v's ordered residual. Both
   parties add a to F and restart. This preserves F subset O(c);
   each continuation adds a new vertex.

All choices can be canonical; the decoder never sees c or the original
sample. Whenever the decoder terminates, the answer is a genuine
closed neighborhood. On arbitrary malformed input it returns the
closed neighborhood of the first graph vertex (allowing a terminal instruction after
t+1 continuations and rejecting any additional continuation), so it is proper on its whole domain. The usual
graph problem concerns nonempty graphs. When the graph has no vertices,
there are no realizable training samples, so both maps have empty domain.

Each continuation consumes one negative transmission and one of the
t+1−|P| available slots in F. A terminal predecessor transmission
takes place only in case 2, so O(c) minus F is still nonempty and at
least one such slot remains. Therefore the number of negative
transmissions is at most t+1−|P|. Store each distinct transmitted
negative once in the labeled subsample. In the side string, index
the sorted stored negatives to encode their order and reuse. A field
of ceil(log2(t+2)) bits suffices for each index (also enough for all
local vertex indices); use a constant number of fields and tag bits
per stage plus one branch bit. There are at most t+2 stages, so the
side cost is O((t+1) log(t+2)). The simple branch costs one positive
and one index. The scheme never stores any nonsample vertex as a
labeled example, including the inferred points a. Greedy packs,
blocked witnesses and centers can all be found by ordinary scans of
the finite known graph. This proves the theorem.
