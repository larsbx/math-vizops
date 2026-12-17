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

![C1 claim relationship graph](images/c1-claim-graph.png)

**Why it matters.** C1 is the priority-zero conjecture of `finite-mandelbrot-research`: two distinct boundary points of the Mandelbrot set are always told apart by some finite separator certificate. That repository's proof definition (`docs/C1_proof_definition_and_priority.md`) rates C1's global form at the strength of MLC, the local connectivity of the Mandelbrot set, which is a central open problem in complex dynamics. The graph shows how far that repository's finite, machine-checked route to C1 is from complete: none of the eight blocks C1 requires is proved yet.

**What to read in it.**

- Every solid line runs from a required block into `C1`; every dashed line ties the same block to the declared assumption set `RequiredBlocksAssumed`. C1 is proved only when all eight are.
- Seven blocks are `SCAFFOLDED`: a checker shape exists, the proof object does not. The eighth, `ResidualClosureNoMissingLinks`, is the `OPEN_FRONTIER` that `finite-mandelbrot-research` names as its priority-zero bottleneck.
- The two theorem-backed claims on the left, the theorem-tag import ledger and its assumption-payload schema, have no edges: nothing proved so far feeds C1 yet.

**What it can't show.** Progress inside a block: the frame shows status labels, so a nearly finished scaffold and an empty one look the same.

_Written against the source at `sha256:b4d96a197b17`; `python -m vizops` says so once the source moves._

> Generated from ledger.json by proof_records/generate_ledgers.py; the status label and the provenance class are that generator's, not this one's.

### PSC mathematical-object catalogue

`ObjectCatalogue` — drawn from [`docs/catalogues/mathematical_objects.toml`](https://github.com/larsbx/pisot-substitution-conjecture-research/blob/main/docs/catalogues/mathematical_objects.toml) in `larsbx/pisot-substitution-conjecture-research`.

![PSC mathematical-object catalogue](images/psc-object-catalogue.png)

**Why it matters.** The Pisot Substitution Conjecture (PSC) asks whether a primitive, irreducible Pisot substitution always gives a dynamical system with pure discrete spectrum. Its classical stationary case now has an externally machine-verified proof by Liu and Liu, which `pisot-substitution-conjecture-research` recorded on 2026-12-12; the nonstationary S-adic case is still open. That repository's own work now aims at constructive witnesses and effective bounds, including for non-unimodular substitutions, and this catalogue is the vocabulary that work is written in.

**What to read in it.**

- 12 of the 22 objects are finite-state. The repository's method turns the spectral question into overlap and coincidence automata, which finite computation can settle.
- Edges run from substitution dynamics on the left, through the automata, into exact algebra: the incidence matrix, the cubic Perron field element and the wedge defect.
- The certificates column holds a single object, and the catalogue says certificates are "never general theorems by themselves".

**What it can't show.** Which relations are proved: every edge is a declared `related` relation with no proof status, so the picture assigns none.

_Written against the source at `sha256:d85858b63948`; `python -m vizops` says so once the source moves._

> The single machine-readable source of docs/mathematical-object-catalogue.md.

### 3/7 wake cycle to Mandelbrot bulb root

`WakeCycleToMandelbrot` — drawn from [`oracles/rational_dynamics_py`](https://github.com/larsbx/finite-math-kernels/tree/9d27bc4508844e72ffc61acb8ba172f7346707d8/oracles/rational_dynamics_py) in `larsbx/finite-math-kernels` (vendored at `9d27bc450884`).

![3/7 wake cycle to Mandelbrot bulb root](images/wake-cycle-3-7.png)

**Why it matters.** The numbers come from `rational_dynamics_py` in `finite-math-kernels`, the estate's shared library of exact kernels, ported there from `kernel/bulbford/wake.py` in `mandelbrot-bulbs-and-ford-circles-research`. Seven doublings modulo 127 return 21 to itself, and the adjacent angles 41/127 and 42/127 name the two external rays that land together at the root of the 3/7 bulb and cut its wake off from the rest of the Mandelbrot set. Integer arithmetic fixes the angles exactly; only the landing is imported theory. One connection is drawn here and by neither repository: a landing pair of rational rays is the kind of separator that C1, in `finite-mandelbrot-research`, asks a finite catalogue to supply for every pair of distinct boundary points.

**What to read in it.**

- The ring is the exact orbit 21 → 42 → 84 → 41 → 82 → 37 → 74 → 21 under doubling mod 127.
- Sorted by angle, 41 and 42 are the closest adjacent pair, which makes them the characteristic pair.
- Violet marks the one step taken on trust: that the two rays land together is the imported Douady–Hubbard / Milnor result [DH/Mil00].

**What it can't show.** The rays and the root themselves: the dashed curves are schematic, and the root c ≈ −0.606357 + 0.412400i is a numerical display aid.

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
