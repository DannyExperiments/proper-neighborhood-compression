# Q3370 independent encoding review

## Checked diagram

This graph forces one continuation followed by a terminal successor instruction. The arrows are an orientation from minimum-degree removal order \(m,v,c,p,a\). Use \(v,c,p,a,m\) as the fixed order for choosing a realizing center, scanning the packing and numbering set elements. The two orders need not coincide.

~~~mermaid
graph LR
    M["m · sampled negative"] --> V["v · blocked packed center"]
    V --> P["p · sampled positive"]
    V --> A["a · inferred vertex"]
    C["c · realizing center"] --> P
    C --> A
    P --> A
~~~

The graph is 2-degenerate since minimum-degree removal has forward degrees \(1,2,2,1,0\), and \(\{v,c,p,a\}\) induces a subgraph of minimum degree two. For \(P=\{p\}\), \(M=\{m\}\), the first realizing center is \(c\). The first packing has only \(v\), with residual \(\{v,a\}\). The residuals of the other candidates \(c,p\) both intersect it at \(a\). The orientation \(m\to v\) allows the decoder to identify \(v\) from \(m\) and the first outneighbor index. The continuation identifies \(a\) and adds it to \(F\). The second packing has \(v,c\), with respective residuals \(\{v\},\{c\}\). Its first feasible center is \(c\), so the terminal successor instruction refers to the same stored \(m\) a second time. The retained sample is \(\{p^+,m^-\}\), and the output is \(N[c]=\{c,p,a\}\). If the negative set is instead \(\{v\}\), this same trace uses the residual-membership mode at both stages. In that version the retained negative vertex itself belongs to the unique residual of the blocked packed center.

## Blocked-center identification

Read \(O(x)=\{x\}\cup N^+(x)\), and let \(c\) be the encoder's chosen realizing center. In the hard branch \(P\subseteq N^+(c)\). The encoder and decoder begin at the same \(F=P\) and compute the same deterministic greedy packing \(L(F)\). On the encoded path, \(F\subseteq O(c)\subseteq N[c]\) and \(M\cap N[c]=\varnothing\). Thus \(F\cap M=\varnothing\) holds even when \(F\) contains inferred vertices. For a chosen \(v\in L(F)\) with \(N[v]\cap M\ne\varnothing\), any \(m\in N[v]\cap M\) satisfies exactly one of two cases.

- If \(m\in O(v)\), then \(m\in O(v)\setminus F\). The residuals in the packing are pairwise disjoint, so \(m\) locates exactly one \(v\in L(F)\). This includes the case \(m=v\).
- If \(m\notin O(v)\), then \(m\ne v\) and the edge is oriented \(m\to v\). An index in the ordered list of at most \(t\) outneighbors of \(m\) locates \(v\). The decoder can verify that the indicated vertex is in its packing.

The membership mode and reverse-edge mode distinguish the two possible uses of one negative. In either case the decoder uses its precomputed graph orientation, the retained negative, and the current \(F\). It does not require membership information for unsaved negatives.

## Termination and simultaneous bounds

Assume \(F\subseteq O(c)\) just before an instruction. If \(F=O(c)\), the final index picks \(c\in F\). Otherwise \(c\) is an eligible candidate with nonempty residual, so a maximal packing is nonempty. If the packing contains a feasible center \(w\), the encoder chooses the first one. A decoder can use the first entry directly or identify \(w\) as the successor of its blocked predecessor. The chosen \(w\) contains \(F\) in its closed neighborhood and misses \(M\). If the pack has no feasible center, maximality gives \(a\in (O(c)\setminus F)\cap(O(v)\setminus F)\) for some packed \(v\). The blocked-center code identifies \(v\), a local index identifies \(a\), and both sides advance to \(F\cup\{a\}\). This adds a fresh point of \(O(c)\) and guarantees termination.

Let \(p=|P|\), \(r\) be the number of continuations, and \(\delta\in\{0,1\}\) indicate a terminal successor instruction. Then \(|F|=p+r\) at termination, so \(p+r\leq |O(c)|\). A successor instruction occurs only if \(F\subsetneq O(c)\), so \(p+r+\delta\leq |O(c)|\leq t+1\). Exactly \(r+\delta\) negative references are emitted. Globally sort the subset of distinct referenced negatives and number its entries. The hard-branch retained sample has \(p+|\{\text{referenced negatives}\}|\leq p+r+\delta\leq t+1\) vertices. The easy branch retains one positive vertex. No reference from the hard branch requires an extra stored positive or a nonsample vertex.

For an explicit wire format, set \(w=\lceil\log_2(t+2)\rceil\). Use one branch bit and, in the hard branch, two bits for the four instruction tags. A blocked-center code has a \(w\)-bit negative rank, a mode bit and an optional \(w\)-bit local outneighbor index. A continuation adds one \(w\)-bit residual index. Stopping at \(c\in F\) uses one \(w\)-bit index, and stopping at the first pack entry uses no further field. Every indexed list has length at most \(t+1\), so this field width suffices throughout. Because the negative subset is available before the decoder reads the side string, each stage can refer to its global rank without forward-reference ambiguity. There are at most \(t+2\) instructions, each of length at most \(3+3w\). The easy branch costs \(1+w\) bits. Hence one scheme simultaneously satisfies \(k_1\leq t+1\) and \(k_2\leq 1+(t+2)(3+3w)\), including \(t=0\).

For malformed side strings, reject on invalid length, field index, packing membership or termination, and return the closed neighborhood of the fixed first vertex. On an empty graph the source's domain \(S(H)\times\{0,1\}^*\) is empty because there is no concept to realize any sample, including the empty sample. Fixed orders resolve ties in all choices and indices. Candidate packing and membership tests also work in disconnected graphs.

## Binary encoding check

A separate in-memory Python check implemented the wire format and enumerated the labeled simple graphs on one through five vertices. It tested each pair of disjoint signed sets once when realizable, choosing the first realizing center as in the proof. All 107,396 cases retained only sampled vertices, met both size bounds, and decoded to a consistent closed neighborhood. In 4,434 cases the bitstring referenced a retained negative more than once. The check also decoded every strict prefix of every encoded bitstring and confirmed that the parser returned a graph vertex, using its fixed fallback for truncated strings. This supplements the packet's structured-action replay by exercising the bit fields and parser.

**Conclusion, high confidence.** The blocked-center code identifies the intended candidate from the retained information and a bounded local index. The global negative ranks preserve order and repetition without increasing the distinct-vertex bound. The packet gives a proper scheme in the sense of the source, with no essential gap found in these claims. [Packet proof](../proof/PROOF.md) · [Source definition](https://arxiv.org/pdf/2604.02949v1#page=2)
