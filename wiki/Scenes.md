# Scenes

Each scene is one entry in [`vizops/sources.toml`](https://github.com/larsbx/math-vizops/blob/main/vizops/sources.toml)
— the only place a source is named — and one `Scene` subclass in
`vizops/scenes.py` that knows its id and nothing else.

<!-- BEGIN generated scene table (python -m vizops --write); do not edit between the markers -->
<!-- Rendered by vizops/surfaces.py from vizops/sources.toml. -->

| Scene | Draws | Source surface | manim scene |
| --- | --- | --- | --- |
| `c1-claim-graph` | C1 claim relationship graph | [`docs/C1_claim_relationship_graph.json`](https://github.com/larsbx/finite-mandelbrot-research/blob/main/docs/C1_claim_relationship_graph.json) in `larsbx/finite-mandelbrot-research` | `ClaimGraph` |
| `psc-object-catalogue` | PSC mathematical-object catalogue | [`docs/catalogues/mathematical_objects.toml`](https://github.com/larsbx/pisot-substitution-conjecture-research/blob/main/docs/catalogues/mathematical_objects.toml) in `larsbx/pisot-substitution-conjecture-research` | `ObjectCatalogue` |
| `wake-cycle-3-7` | 3/7 wake cycle to Mandelbrot bulb root | [`oracles/rational_dynamics_py`](https://github.com/larsbx/finite-math-kernels/tree/9d27bc4508844e72ffc61acb8ba172f7346707d8/oracles/rational_dynamics_py) in `larsbx/finite-math-kernels` (vendored at `9d27bc450884`) | `WakeCycleToMandelbrot` |

<!-- END generated scene table -->

## Gallery

Stills are produced locally (`python -m vizops still <id>`) and committed to
`wiki/images/`; CI cannot render them, for the reasons in
[[Rendering and viewing]].

Four repositories and two conjectures appear below. They are different
things, and the text names each one in full:

<!-- BEGIN generated name key (python -m vizops --write); do not edit between the markers -->
<!-- Rendered by vizops/surfaces.py from the [[name]] entries in vizops/sources.toml. -->

| Name | What it is |
| --- | --- |
| `finite-mandelbrot-research` | The repository that owns C1 and the C1 claim graph |
| `finite-math-kernels` | The estate's shared library of exact kernels; rational_dynamics_py lives here |
| `mandelbrot-bulbs-and-ford-circles-research` | The repository kernel/bulbford/wake.py was ported from |
| `pisot-substitution-conjecture-research` | The repository that studies PSC and owns the object catalogue |
| `C1` | A conjecture in finite-mandelbrot-research: finite separators tell apart every two distinct boundary points of the Mandelbrot set |
| `PSC` | The Pisot Substitution Conjecture, a published mathematical problem, not a repository |

<!-- END generated name key -->

<!-- BEGIN generated gallery (python -m vizops --write); do not edit between the markers -->
<!-- Rendered by vizops/surfaces.py from vizops/sources.toml and the stills in wiki/images/. -->

### C1 claim relationship graph

`ClaimGraph` — drawn from [`docs/C1_claim_relationship_graph.json`](https://github.com/larsbx/finite-mandelbrot-research/blob/main/docs/C1_claim_relationship_graph.json) in `larsbx/finite-mandelbrot-research`.

**The background.**

The Mandelbrot set is the set of complex numbers c for which repeatedly applying z ↦ z² + c, starting from z = 0, never runs off to infinity. Douady and Hubbard showed that its outside can be mapped conformally onto the outside of a disc; the disc's radial lines then become external rays, curves running in from infinity to the set, each labelled by an angle measured in whole turns. Rays at rational angles land on the set, sometimes two at the same point. Two rays landing together, with their landing point, cut the plane in two, and that is the classical way to tell two points of the set apart: find such a pair with one point on each side.

Whether every two distinct points of the set can be told apart this way is unknown. Schleicher showed it is equivalent to the set being locally connected, the MLC conjecture, and Douady and Hubbard showed that MLC would make this description by rays a complete account of the set's shape. It is the central open problem about the Mandelbrot set.

**The figure.**

![C1 claim relationship graph](images/c1-claim-graph.png)

**Why it matters.** C1 is `finite-mandelbrot-research`'s version of that question for boundary points, with one change: the separating ray pairs must come from a catalogue that a computer can enumerate and check finitely. C1 says two distinct boundary points are always separated by some entry of that catalogue, and that repository's proof definition (`docs/C1_proof_definition_and_priority.md`) rates its global form as strong as MLC. The graph is that repository's own account of how far its route to C1 has got: none of the eight blocks C1 requires is proved yet.

**What to read in it.**

- Every solid line runs from a required block into `C1`; every dashed line ties the same block to the declared assumption set `RequiredBlocksAssumed`. C1 is proved only when all eight are.
- Seven blocks are `SCAFFOLDED`: a checker shape exists, the proof object does not. The eighth, `ResidualClosureNoMissingLinks`, is the `OPEN_FRONTIER` that `finite-mandelbrot-research` names as its priority-zero bottleneck.
- The two theorem-backed claims on the left, the theorem-tag import ledger and its assumption-payload schema, have no edges: nothing proved so far feeds C1 yet.

**What it can't show.** Progress inside a block: the frame shows status labels, so a nearly finished scaffold and an empty one look the same.

_Written against the source at `sha256:b4d96a197b17`; `python -m vizops` says so once the source moves._

> Generated from ledger.json by proof_records/generate_ledgers.py; the status label and the provenance class are that generator's, not this one's.

### PSC mathematical-object catalogue

`ObjectCatalogue` — drawn from [`docs/catalogues/mathematical_objects.toml`](https://github.com/larsbx/pisot-substitution-conjecture-research/blob/main/docs/catalogues/mathematical_objects.toml) in `larsbx/pisot-substitution-conjecture-research`.

**The background.**

A substitution rewrites each letter of a small alphabet as a word: the Tribonacci substitution sends 1 to 12, 2 to 13 and 3 to 1. Applying it again and again to 1 grows an infinite word, 1213121121312…, and laying that word out as a row of tiles, one tile length per letter, gives a tiling of the line and a dynamical system: the tiling seen from every possible shift. Counting how often each letter appears in each image gives the incidence matrix, whose largest eigenvalue measures how fast the words grow. When that eigenvalue is a Pisot number (an algebraic integer above 1 whose other conjugates all lie inside the unit circle, as for the golden ratio), the tiling is expected to be as ordered as a non-periodic system can be: pure discrete spectrum, meaning it behaves like a rotation on a torus. For Tribonacci that order is visible as the Rauzy fractal, three fractal pieces that fit together to tile the plane.

The Pisot Substitution Conjecture (PSC) says this always happens for primitive, irreducible Pisot substitutions.

**The figure.**

![PSC mathematical-object catalogue](images/psc-object-catalogue.png)

**Why it matters.** PSC's classical stationary case now has an externally machine-verified proof by Liu and Liu, which `pisot-substitution-conjecture-research` recorded on 2026-12-12; the nonstationary S-adic case is still open. That repository's own work aims at constructive witnesses and effective bounds, including for non-unimodular substitutions, whose incidence matrix has determinant other than ±1 and where a purely Euclidean picture loses information carried at finite, p-adic places. This catalogue is the vocabulary that work is written in.

**What to read in it.**

- 12 of the 22 objects are finite-state. The repository's method turns the spectral question into overlap and coincidence automata, which finite computation can settle.
- Edges run from substitution dynamics on the left, through the automata, into exact algebra: the incidence matrix, the cubic Perron field element and the wedge defect.
- The certificates column holds a single object, and the catalogue says certificates are "never general theorems by themselves".

**What it can't show.** Which relations are proved: every edge is a declared `related` relation with no proof status, so the picture assigns none.

_Written against the source at `sha256:d85858b63948`; `python -m vizops` says so once the source moves._

> The single machine-readable source of docs/mathematical-object-catalogue.md.

### 3/7 wake cycle to Mandelbrot bulb root

`WakeCycleToMandelbrot` — drawn from [`oracles/rational_dynamics_py`](https://github.com/larsbx/finite-math-kernels/tree/9d27bc4508844e72ffc61acb8ba172f7346707d8/oracles/rational_dynamics_py) in `larsbx/finite-math-kernels` (vendored at `9d27bc450884`).

**The background.**

![3/7 wake cycle to Mandelbrot bulb root: where it is](images/wake-cycle-3-7-context.png)

The Mandelbrot set is the set of complex numbers c for which repeatedly applying z ↦ z² + c, starting from z = 0, never runs off to infinity. Its large heart-shaped body, the main cardioid, is where that orbit settles onto one attracting point. Around the cardioid hang bulbs, one for each fraction p/q in lowest terms. Inside the p/q bulb the orbit settles instead onto a cycle of q points, and each step of the cycle carries it p/q of a turn around the fixed point the cycle surrounds. The 3/7 bulb sits on the upper left of the cardioid, between the large 1/2 disc and the 1/3 bulb at the top: there the orbit cycles through 7 points, moving 3/7 of a turn at each step. The bulb touches the cardioid at a single point, its root, c ≈ −0.606357 + 0.412400i, and the first junction of its antenna has 7 branches meeting at it.

In the picture, the grey box on the left marks the 3/7 bulb, and the right panel is the inside of that box: the large round body is the 3/7 bulb, the cardioid fills the lower right corner, and the root, where they touch, is ringed in violet. The seven-armed star at upper left is the first junction of the bulb's antenna.

Douady and Hubbard showed that the outside of the set can be mapped conformally onto the outside of a disc; the disc's radial lines then become external rays, curves running in from infinity, each labelled by an angle measured in whole turns. Rays at rational angles land on the set. Exactly two land at the root of the 3/7 bulb, at angles 41/127 and 42/127; they are the two yellow curves. Coming in from far outside the set, they stay a hair apart all the way down, then part around the bulb and meet again at the root, so that together with the root they fence off the bulb and everything that grows from it. That fenced-off region is the 3/7 wake.

**The figure.**

![3/7 wake cycle to Mandelbrot bulb root](images/wake-cycle-3-7.png)

**Why it matters.** Why these two fractions? Far from the set, z ↦ z² + c behaves like squaring, and squaring doubles angles, so on external angles the map acts as doubling: θ ↦ 2θ, keeping only the fractional part. A cycle of 7 needs angles that come back to themselves after 7 doublings, and those are exactly the fractions with denominator 2⁷ − 1 = 127; their binary expansions repeat every 7 digits, 41/127 = 0.0101001 0101001… and 42/127 = 0.0101010 0101010….

Among them, one orbit has the property the 3/7 bulb demands: 21 → 42 → 84 → 41 → 82 → 37 → 74 → 21, in 127ths. Listed in order around the circle, 21, 37, 41, 42, 74, 82, 84, each doubling moves every angle exactly 3 places along, wrapping round: a rotation by 3/7, the same rotation the bulb's 7-cycle makes. The two neighbours with the smallest gap, 41 and 42, are the angles of the two rays that land at the root, and their gap, 1/127 of a turn, is the share of all external angles that lead into the wake. Which bulb this is, where it is attached and how much of the set hangs from it are all fixed by arithmetic modulo 127.

That is why `finite-mandelbrot-research` cares. It aims to describe the Mandelbrot set through finite, exactly checkable certificates, and this is the model case: the arithmetic above is finite and is checked exactly by `rational_dynamics_py` from `finite-math-kernels`; the one step taken from the literature is that the two rays really do land together [DH/Mil00]. A pair of rays landing together is also exactly the kind of separator that repository's conjecture C1 asks a finite catalogue to supply for every two distinct boundary points.

**What to read in it.**

- The ring: the 7-point orbit under doubling, 21 → 42 → 84 → 41 → 82 → 37 → 74 → 21, in 127ths.
- The row beneath: the same angles in order around the circle. Doubling sends each one 3 places to the right, wrapping round: the 3/7 rotation.
- Yellow: the closest neighbours, 41/127 and 42/127, the angles of the two rays at the root; their gap of 1/127 is the wake's share of all angles.
- Violet: the root where the two rays land, a fact taken from [DH/Mil00] rather than computed.

**What it can't show.** The rays and the bulb themselves: the frame is the arithmetic, not a picture of the set. The background picture is a numerical display aid: an escape-time rendering, with the two rays traced by Newton's method (`tools/mandelbrot_context.py`) and the root placed with the cardioid formula c = e^(2πiθ)/2 − e^(4πiθ)/4 at θ = 3/7.

_Written against the source at `sha256:c16a8000be2b`; `python -m vizops` says so once the source moves._

> Exact cycle data for p/q = 3/7 are the vendored rational_dynamics_py's (ported from kernel/bulbford/wake.py in mandelbrot-bulbs-and-ford-circles-research); the root coordinate is a numerical display aid and the rational parameter-ray landing relation is the imported [DH/Mil00].

<!-- END generated gallery -->

## What makes an artifact drawable

* It is an **owned source surface** its repository checks: normally a machine-readable artifact, or an exact module interface when VizOps calls that module rather than reimplementing it.
* It **declares its own vocabulary** — the classes nodes can be in, and the
  kinds edges can be. vizops colours and columns by that declaration.
* Its nodes carry an id and a label; its edges name two node ids.

An artifact that meets those is a few lines of adapter away
([[Adding a scene]]). One that does not is usually better fixed upstream: the
declaration a figure needs is the same declaration a reader of the artifact
needs.
