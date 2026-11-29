# Five-vertex compression trace

The GIF and standalone viewer trace a realizable sample with positive p and negative m. The graph has oriented edges m→v, v→p, v→a, c→p, c→a and p→a. The scan order is v,c,p,a,m. Gold rings identify the shared working set. The layout can rotate without altering any edge.

| Step | Shared information | Consequence |
|---|---|---|
| Start | F={p} | c realizes the labels. |
| First packing | Ordered list [v] | The residuals of v and c both contain a. |
| Continue | m points to v | A local residual index identifies a and enlarges F to {p,a}. |
| Second packing | Ordered list [v,c] | Reusing the same negative identifies v. A successor instruction selects c. |
| Return | N[c]={c,p,a} | The chosen concept contains the positive and avoids the negative. |

The encoder retains p and m with their labels. It refers to m twice in the side string and infers a without storing it. Each slide is an example of the proof mechanism. The theorem bounds the description for every finite graph of the stated degeneracy.

Open `explore.html` locally to step through the example and rotate the graph. To regenerate the diagram and viewer in a Python environment with Pillow, run `python3 make_guide.py --font PATH_TO_FONT.ttf` from this directory. The generator checks the chosen center, the two greedy packings and the final neighborhood against the displayed graph before rendering.
