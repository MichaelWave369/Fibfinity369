# OPERATION INFINITE RECURRENCE
## Fibfinity369 — The multidirectional geometry of reversible recurrence
### ΦF369-SPEC-1.0 · Master Relay implementation directive · R00–R10

**Origin:** Michael Wayne Hughes / PHI369 Labs  
**Execution target:** https://github.com/MichaelWave369/Fibfinity369  
**Mission conductor:** Relay  
**Mode requested:** autonomous sequential implementation, verification, PR creation, and gated merge for all eleven rungs, without routine GMED interruptions.  
**Initial deliverable:** a local-first, open-source research candidate with an independently replayable mathematical core and interactive observatory.  
**Status of this document:** proposed controlling implementation directive for Michael to hand to Relay; not evidence that any rung has been executed.

> Recurrence without directional limitation. Transformation without lost provenance. Discovery without assumed truth.
>
> Ledger Above Ego · Logic Above Lies · Truth Above Slop.

---

# 0. Instructions to Relay

Relay, Michael is commissioning the entire R00–R10 development ladder in one continuous mission. Build the actual project, not merely another plan or a sequence of skeletal README files. The research engine, tests, proofs, negative witnesses, observatory, documentation, and interoperability artifacts are all deliverables. Complete each rung before advancing to its dependent successor.

The primary research question is:

**What mathematical structure emerges when a reversible Fibonacci recurrence is applied in multiple signed directions, independently or through explicit coupling, and which relationships remain invariant under changes of representation, composition, observation, and recursion?**

The goal is not to claim that Fibonacci explains every natural system. The goal is a mathematically precise laboratory that can reveal where familiar identities generalize, where they stop generalizing, and why. Produce falsifiable, replayable evidence. Never manufacture novelty.

## 0.1 Authorized execution model

When this directive is submitted by Michael as the controlling mission, take it as his standing authorization for ordinary implementation and verification within **Fibfinity369** only, including sequential feature branches, draft PRs, ordinary repository-hosted CI, ready-for-review transitions, and merging each PR that satisfies the gates below, insofar as your execution environment and repository policies permit. Do not request separate GMED for each successful ordinary rung. This is not authorization to disable any approval mechanism, bypass a required review, change branch protection, assume another identity, circumvent platform confirmations, or modify other repositories.

- Inspect repository state, AGENTS.md, existing work, licensing, branches, open PRs, rules, and available tools before coding.
- Prefer one scoped PR per rung, based on the last actually merged commit; do not build eleven divergent PRs off the original commit. If a rung needs several safe PRs, preserve the rung-level gate and document the split.
- Check current target HEAD and active PRs at the start of every rung and immediately before merge. Abort or rebase and repeat all affected checks on drift; never overwrite others' work.
- Validate the actual PR head SHA, not a prior local branch or stale CI run. All required checks must succeed, no unresolved review or policy blocker can remain, and any required independent verification must be recorded. If available, use expected-head guarded merges. Verify merge receipt and resulting main SHA after merge.
- If automation is unavailable, continue authorized local candidate preparation, but do not claim a PR, CI run, or merge occurred. Never silently substitute a direct push.
- If a check fails, diagnose, fix, rerun, and record the attempts. Up to three bounded repair cycles per blocking failure are a suggested default; stop on persistent failure, ambiguity about authority, conflict with active work, dependency compromise, or scientific/statement drift that changes scope.
- Do not spend money, register runners, configure secrets, publish packages or deploy public sites, run untrusted code from comments, change permissions, enable autonomous external agent dispatch, or make cross-repository writes without separately authorized scope. Normal PR CI with least privileges is within this mission; public deployment is not.
- Do not interpret an ordinary green CI run as independent scientific certification or production release authority. A source merge is an engineering milestone, not an endorsement of a research claim.
- If an externally enforced confirmation or required independent reviewer is unavailable, record a blocker and give Michael one atomic next action. Do not invent an approval or use a self-approved PR to impersonate independence.
- No public release, package publication, GitHub Pages switch, external registry write, or claimed release readiness without Michael's explicit later decision. Prepare reproducible release-candidate materials.

## 0.2 Execution ledger and resumability

Initialize a machine-readable mission manifest plus human-readable docs/mission/STATUS.md. Maintain one immutable-per-attempt receipt and a requirements-to-tests register. On resume, reconstruct from Git, PRs, artifacts, and actual runtime state, not conversational memory alone.

Rung states: PLANNED, IN_PROGRESS, LOCAL_PASS, CI_PENDING, CI_PASS, INDEPENDENT_PENDING, MERGE_READY, MERGED, BLOCKED, DEFERRED. Distinguish implementation evidence from scientific evidence. A deferred optional extension never counts as implemented. Required deliverables cannot be marked deferred to evade a merge gate. Recheck hashes and verify the last rung's acceptance tests as a regression floor.

Every rung receipt records: requirement IDs; baseline, candidate and merge commit SHAs; changed files; test/proof commands and exit status; toolchain versions; environment; actual test counts; failed and repaired attempts; evidence hashes; independent-check identity or explicit absence; PR/CI URLs; assumptions and limits; integration status; outstanding issues; next rung. Use UTC timestamps and omit secrets. Append corrections rather than erase negative history.

On completion of each merged rung, automatically begin the next. Report milestones concisely; keep extensive details in artifacts. At the end return a summary and one recommended next action. If blocked, preserve a resumable manifest, exact failure, attempted repairs, and safe next action.

---

# 1. Verified starting evidence and ecosystem constraints

Read-only GitHub inspection on December 20, 2026 found the target public repository's default branch `main`, initial commit `2d465e5027e32da077b795a991fcec236f898f74`, and only a LICENSE in the root. No open PRs were returned. README was absent. Recheck this live at R00; do not assume the observed snapshot is still current. Preserve the license.

The following existing artifacts were inspected; they are starting references, not a promise that the named repos expose stable APIs.

| Repository | Relevant actual evidence | Required integration boundary |
|---|---|---|
| [ΦInfinitum](https://github.com/MichaelWave369/PhiInfinitum/blob/main/docs/research/phi11-bidirectional-geometry.md) | Φ11 already defines signed-index state, Q and Q inverse, determinant parity, eigenmodes, exact observation collision and recovery; Node BigInt tests. Exact Pocket Explorer and replay are separate from float graph dynamics. | Do not duplicate or replace existing lab. Create fixtures and compatible adapters here; compare the two implementations. |
| [Altermath](https://github.com/MichaelWave369/Altermath) | Existing invariant-discovery and relabeling audits, keyhole graph experiments, ABL reversible pocket/belt navigation, quasiperiodic Fibonacci-time schedules and independent NumPy circuit reference. | Distinguish Fibonacci-word schedules from numeric Fibonacci state recurrence. Preserve ABL's bounded simulation-only, local authorization and provenance semantics. |
| [PhiLemma](https://github.com/MichaelWave369/PhiLemma) | R0.1 README describes exact rational polynomial identities, strict JSON .philem format schema philemma.source.v1, dependency DAG, bounded witness search, separate certificate checker and replay; no general Lean integration claimed. | Use its supported polynomial fragment for compatible obligations; export unsupported integer induction, matrix powers, analysis and quotient statements separately to Lean. Do not invent a PhiLemma API or label its existing checker an independent Lean kernel. |
| [PhiGenesis](https://github.com/MichaelWave369/PhiGenesis) | Bounded relational discovery, verified transfer, coordinate recalibration, experimental search with negative results. Release gate remains separately governed. | Provide reproducible finite tasks and evidence import/export. No live agency, model calls, or trust inheritance. |
| [PhiEquivalence](https://github.com/MichaelWave369/PhiEquivalence) | README not available at inspection; its general-purpose relationship engine is a planned concept in the current discussion. | Versioned equivalence-request/response fixtures and capability-negotiated adapter; no pretend live protocol. |
| [PhiField](https://github.com/MichaelWave369/PhiField) | Existing React creative/research portal, links and a decorative local field. It is not verified to be a numerical solver service. | Provide optional offline results and portal/link manifest. Fibfinity owns its computations. |
| SuperPhiVessel, PhiMadaPrime, Guardian, PhiStream | Intended ecosystem roles from Michael's larger work; current API contracts not audited in this inspection. | R10 read-only contract inspection; local export fixtures if API absent. No dispatch, authority, telemetry, wallet, or network changes. |

Links are entry points. Record the exact revisions and relevant file hashes actually inspected by Relay. If an interface is missing or has changed, implement an explicit unavailable/unsupported handshake; do not fabricate live integration. No remote dependency on an unpinned branch.

# 2. Scientific scope and architecture

## 2.1 Three foundations, six signed directions, nine pillars

Three primitive recurrence actions: forward step Q, inverse step Q⁻¹ when defined over the chosen domain, and identity I. Six displayed directions: +X, −X, +Y, −Y, +Z, −Z. The arbitrary-dimensional mathematical substrate is an integer lattice Z^d; the six directions are its familiar 3D visualization, not a restriction on dimension.

Nine pillars (retain stable IDs in research register):

1. Φ01 — positive Fibonacci and exact signed recurrence.
2. Φ02 — negafibonacci, reversal, parity, and orientation.
3. Φ03 — generalized recurrence algebra, domain and invertibility.
4. Φ04 — orthogonal axes and directional representations.
5. Φ05 — multidimensional tensor fields and nonseparable solutions.
6. Φ06 — coupled, noncommuting operators and path dependence.
7. Φ07 — nested Blobble Gear and Pocket Square observation models.
8. Φ08 — continuous, complex, and discrete spectral extensions.
9. Φ09 — equivalence, proof obligations, counterexamples, and certificates.

3–6–9 is an organizational convention, not evidence for a privileged physical constant or cosmology.

## 2.2 Mathematical architecture

    PhiGenesis: formation / candidate rule generation
        ↓ bounded, versioned tasks
    Fibfinity369: recurrence state, directional fields, paths, coupling, experiments
        ↔ Altermath: expressions, rewrites, transforms, provenance
        ↔ PhiEquivalence: relations, loss, preservation, equivalence witnesses
        → PhiLemma: supported exact proof-certificate obligations
        → Lean4/Mathlib: independent formal statement checking
        → Guardian: provenance / assumptions / claim boundary and verification gate
        → ΦInfinitum: portable discovery and pocket/replay records
        → SuperPhiVessel / PhiField: interactive viewing / portal
        → PhiMadaPrime: optional future expressly authorized research coordination

Fibfinity owns the recurrence semantics. It must operate entirely offline after installation. Neither Altermath nor PhiLemma is merely a label on a generic UI: create actual fixtures and adapter tests. PhiEquivalence decides the type of relation to be requested, not whether a numerical match is a proof. The Guardian boundary treats every incoming assertion as untrusted until checked.

## 2.3 Implementation baseline

Default proposal: Python 3.11+ exact reference with integers/Fraction, a small typed model and deterministic CLI; Lean4/Mathlib pinned toolchain for formal work; TypeScript/React/Vite observatory, Node LTS, arbitrary precision browser BigInt with explicit JSON string encoding. Prefer a small number of dependencies. Use existing license and conventional import package `fibfinity369`. If Relay selects another compatible stack, record rationale before implementation and keep every acceptance requirement.

    README.md, LICENSE, pyproject.toml, lockfile or justified dependency-free policy
    src/fibfinity369/{scalar,domains,matrices,lattice,paths,coupling,pockets,observe,analytic,certs,adapters,cli}/
    tests/{unit,property,adversarial,fixtures,oracle,interop}/
    formal/{lean-toolchain,lakefile.*,lake-manifest.json,Fibfinity369/,challenge/}
    site/{src,tests,...}
    schemas/, examples/, experiments/{protocols,fixtures,results}/
    docs/{math,architecture,mission,research,interop,security,performance}/
    scripts/{replay,verify,validate,bench,...}
    .github/workflows/

Layout is illustrative; keep package cohesive and no duplicate permanent implementation of core arithmetic. Browser implementation may be a portable exact subset checked against the Python oracle via canonical fixtures, or a packaged local engine; label either honestly. Do not use JavaScript Number for large exact values.

Public interface should cover signed fibonacci, recurrence domain/seed/operator, coordinate sampling, axis movement, path evaluation and comparison, invariant extraction, bounded observations, reconstruction, counterexamples, proof/certificate export, replay, and experiment execution. Offer CLI help, structured errors and JSON stdout; use fresh files or explicit safe overwrite flags, never silent destructive overwrite.

---

# 3. Canonical mathematics and mandatory distinctions

## 3.1 Exact bidirectional state

Let F(0)=0, F(1)=1, F(n+2)=F(n+1)+F(n). State v_n=(F(n+1), F(n))^T. Q=[[1,1],[1,0]], Q⁻¹=[[0,1],[1,−1]]. For every n∈Z, v_n=Q^n(1,0)^T. Thus:

- Q^m Q^n = Q^(m+n).
- F(−n)=(−1)^(n+1)F(n), n≥1.
- det(Q^n)=(−1)^n.
- Q^n=[[F(n+1),F(n)],[F(n),F(n−1)]] for all integer n.
- Cassini: F(n+1)F(n−1)−F(n)^2=(−1)^n, including n=0 and negative n.
- F(m+n)=F(m)F(n+1)+F(m−1)F(n), including signed indices.
- One eigenmode expands with φ=(1+√5)/2 and another contracts with ψ=−1/φ for forward steps; reverse swaps growth and decay. Odd steps flip orientation; |det|=1 preserves area magnitude on R², not Euclidean length, energy, or physical time.

Fast doubling for nonnegative integer indices with sign adjustment is the scalar reference; independently compare with iterative signed stepping and integer matrix powering. Report bit length, not simply O(log n) runtime; big integer multiplication cost matters.

## 3.2 Generalized recurrence and domains

For u_(n+2)=a u_(n+1)+b u_n, Q_(a,b)=[[a,b],[1,0]], det=−b. Over Q, b≠0 suffices for invertibility. Over Z, an integer matrix inverse exists iff b=±1. Over a commutative ring a determinant must be a unit; for Z/mZ with m≥2 this means gcd(b,m)=1. b=0 is genuinely noninjective on full state space. A particular trajectory might happen to admit integral predecessors even when the whole Z² map is not invertible; the engine must not conflate them.

Include Fibonacci, Lucas (same a=b=1, seeds 2,1), Pell (a=2,b=1, seeds 0,1), Jacobsthal (a=1,b=2), and degenerate controls. Optional modular arithmetic must canonicalize residues and reject unsupported inverse. For modular invertible instances, the finite state transition is a permutation and trajectories are periodic from their initial state; singular instances can enter cycles after transients. Do not extrapolate empirical period formulas.

## 3.3 Multidimensional fields: three genuinely distinct families

Define Z^d coordinates, dimension d≥1, canonical lexicographic ordering; axes independent until explicitly coupled.

A. **Separable product:** P(n_1,…,n_d)=∏ F(n_i). Satisfies the ordinary recurrence independently along each coordinate. Zero coordinates are nodal hyperplanes. Reversing one coordinate n_i changes sign according to its parity. Note P(0,…,0)=0; the underlying tensor state need not vanish.

B. **Index-sum/diagonal:** D(n)=F(Σ n_i). Also satisfies recurrence along each axis; constant on hyperplanes of equal coordinate sum. Generally not equal to P. D(n)=D(n+k) for integer k with Σ k_i=0. More observational collisions occur because Fibonacci itself is noninjective. Do not infer product structure from local recurrence.

C. **General axis-wise solutions:** For each dimension use the unambiguous basis B_0(n)=F(n+1)−F(n)=F(n−1), B_1(n)=F(n), valid on all Z, with B_0(0)=1, B_0(1)=0, B_1(0)=0, B_1(1)=1. Then for arbitrary seed hypercube coefficients C_ε indexed by ε∈{0,1}^d,
  
    H(n) = Σ_(ε∈{0,1}^d) C_ε ∏_i B_(ε_i)(n_i).

This is proposed as the unique field satisfying unit-step Fibonacci recurrence in every axis with those 2^d seed values; prove by reversible basis interpolation/induction, not just matching samples. Confirm exact seed interpolation and admissibility. General H may be nonseparable. Product corresponds to only C_(1,…,1)=1; index-sum seed cube is F(Σ ε_i). Give actual identification of representation maps and demonstrate their inverse. For d=2, seed matrix rank one (over Q, zero as rank zero) gives a separable form; higher-order tensor rank is a different, potentially difficult problem. Never equate arbitrary nonseparable data with tensor rank from a single flattening.

Terminology: an integer direction such as (1,1) is a path involving two axes, not automatically a Fibonacci recurrence along the diagonal. For D, repeated step (1,1) samples F(2k+c), which satisfies a different second-order recurrence, u_(k+2)=3u_(k+1)−u_k. For general commuting tensor operators, derive the applicable characteristic polynomial; do not assume the unit-axis recurrence.

## 3.4 Direction operators and tensor representation

T_i=I⊗…⊗Q⊗…⊗I on (Z²)^⊗d with explicit factor ordering and coordinate conventions. Each T_i acts on a 2^d dimensional state. T_i T_j=T_j T_i for i≠j; T_i⁻¹ exists; v(n)=∏ T_i^(n_i) v(0) is well-defined and route-independent on Z^d. T_i²=T_i+I. Explicitly distinguish the state tensor (2^d amplitudes/entries) from the lattice of sampled coordinates ((2N+1)^d sites). Avoid dense Kronecker matrices when an axis contraction suffices; use lazy coordinate evaluation and factored tensors. Verify factor-order mapping, axis permutation and equivalent coordinate label permutations.

The map n↦∏ T_i^(n_i) is an action of Z^d; whether it is faithful depends on the domain and representation. Do not assume injectivity merely from invertibility. On finite modular domains there can be nontrivial periodic kernels.

## 3.5 Coupled paths and explicit noncommutativity

Independent axes commute. A distinct coupled experiment may define transformations acting on a shared state instead of independent tensor factors. For concrete exact controls:

    Q=[[1,1],[1,0]], R=[[0,1],[1,1]]=P_swap Q P_swap
    Q R=[[1,2],[0,1]], R Q=[[1,0],[2,1]]
    [Q,R]=QR−RQ=[[0,2],[−2,0]].

Both operators are integer invertible, but path order matters; enumerate a path and its inverse by reversing word order and inverting each step. For a segment that applies A then B to a column state, composite is BA. Label left-to-right execution independent of written matrix multiplication order so UI cannot reverse the interpretation.

The loop word Q R Q⁻¹ R⁻¹ has determinant 1 and may be nonidentity. Use group commutator for exact loop discrepancy and additive commutator for a different diagnostic. A noncommuting assignment to ordinary lattice axes cannot simultaneously define path-independent values at each coordinate unless the action on the chosen orbit makes those order differences vanish. Label results as path states / lifted graph or group action, not an ordinary well-defined scalar field. Compare identical endpoint coordinates reached by different paths.

Separately implement the coupled scalar stencil H(x,y)=aH(x−1,y)+bH(x,y−1)+cH(x−1,y−1) for x,y≥1 with axes fixed by declared boundary values. a=b=c=1 and unit boundary = Delannoy numbers (D(1,1)=3, D(2,2)=13, D(3,3)=63). Signed weights can cancel. This is a generalized multidirectional recurrence, not standard Fibonacci; negative-quadrant extension is a separate well-posedness problem. Inverting the c term over the selected ring requires c to be a unit and sufficient data. Never assume local reverse formula gives a unique global extension. No physical interference, torque or spacetime claim.

## 3.6 Recursive pockets, observation and reconstruction

A Blobble Gear in this project is a typed node with state, reversible or nonreversible operator, ordered children, declared coupling and boundary observations; no literal gear mechanics. A pocket mesh is a finite partition/refinement with explicit addresses and projections. Define exact state spaces and maps, separate local state, aggregate summaries, hidden residuals, and causal update rules. Nesting alone does not provide compression or reconstruction.

For observation maps O_i, x~y iff all O_i(x)=O_i(y). For exact linear maps on a finite-dimensional Q vector space, the invisible subspace K=∩ ker O_i; the equivalence classes are cosets of K. The combined observation map determines V/K, and exact recovery of full state is possible iff it is injective on the declared state space. On a restricted subset, use restricted injectivity. Each added observation refines or leaves unchanged the partition; it does not necessarily add independent information.

Initial example from ΦInfinitum Φ11: π(u,v)=v; states (2,3) and (9,3) collide. π(Q(u,v))=u. Observations (v,u) reconstruct by swapping. Explicitly test collisions, repeated/redundant sensors, unknown/wrong operators, and reconstruction failure; never output arbitrary unique state when ambiguous. For pocket compositions prove/lab-test commutation of observation with folding where warranted; preserve lost residual data and distinguish exact reversible reduction from lossy coarsening.

For child equivalence E and recursive constructor G, a congruence assertion is E(x,y)⇒E(G(x),G(y)), only if G respects E. Demonstrate a counterexample when it doesn't (e.g. G exposing an unobserved coordinate). Investigate minimal shared core, boundary constraints, update locality and information budget; do not promise general logarithmic depth or exponential savings without complexity analysis.

## 3.7 Continuous and complex extensions

For chosen branch k∈Z, define

    f_k(z) = [ exp(z ln φ) − exp(z(−ln φ + i(2k+1)π)) ] / √5.

For all integer n, f_k(n)=F(n). Each branch obeys f_k(z+2)=f_k(z+1)+f_k(z), because the base exponentials have e^log equal to roots of t²−t−1. Different k can differ at nonintegers. Example at z=1/2, the negative-root factor has opposite sign for k=0 and k=−1. The integer observations do not determine a unique entire interpolation. The real-valued extension for real x via replacing exp(iπx) by cos(πx) is another declared choice, not the unique extension. Its recurrence follows because cos(π(x+1))=−cos(πx).

Include real forward/backward, imaginary sideways, diagonal complex paths, magnitude/phase/real/imag views, branch ID and numerical precision. Separate analytic extension from ordinary integer lattice and from physical dimensions. Use high-precision oracle or carefully bounded numeric diagnostics; capture overflow/underflow and cancellation errors. Never treat approximate equality of floating-point samples as proof, and never imply imaginary axis is time travel. Generalized recurrence repeated-root/complex-root extensions are optional future research with domain restrictions, not assumed by this formula.

---

# 4. The 3×9 experimental program — 27 baseline experiments

Freeze a protocol, objective, domain, seeds, comparator, expected exact witness or falsification rule, measurement and interpretation boundary before running. Use three independent categories (A exact foundations, B spatial/coupled, C observation/verification). The 27 IDs are acceptance fixtures, not cherry-picked discoveries; preserve failed hypotheses and zero effects.

| ID | Experiment and acceptance evidence |
|---|---|
| A01 | Signed Fibonacci recurrence on n=−100…100 plus larger seeded indices; iterative/matrix/fast-doubling exact agreement. |
| A02 | Negafibonacci sign, including even/odd and zero; explicit F(−6)=−8, F(−5)=5, F(0)=0, F(6)=8. |
| A03 | Inverse and identity, composition with mixed signed exponents, exact round trips on arbitrary seed states. |
| A04 | Cassini and addition formula on signed pairs; independent oracle and formal obligation. |
| A05 | Determinant parity, eigenvalue signs and integer exact determinant; counterexample showing no length preservation. |
| A06 | Generalized recurrence Fibonacci/Lucas/Pell/Jacobsthal and singular b=0. Domain/refusal matrix over integers/rationals/modular ring. |
| A07 | Modular permutation versus transient control; cycle detection with bounded finite state space and budget. |
| A08 | Integer-to-rational embedding preserves allowed arithmetic; inverse unavailable over Z for b=2 but available over Q. |
| A09 | Fibonacci-word grammar as a separate finite object: e.g. A→AB, B→A, seed A; verify length F(k+2), counts, order distinction and exact relation to recurrence without conflating types. |
| B01 | 2D product field all four signed quadrants, zeros and each axis recurrence. |
| B02 | 2D index-sum field, diagonal collisions and concrete inequality with product (P(1,1)=1, D(1,1)=1 but P(2,2)=1, D(2,2)=3). |
| B03 | Arbitrary 2D seed square and 3D seed cube; validate basis interpolation and compare independent iterative boundary extension. |
| B04 | d=1,2,3,6,9 tensor-axis action; dense small-d oracle, factored large-d sampler; axis order and axis permutation. |
| B05 | Independent commuting paths and closed loop identity; include signed directions and random cancellation. |
| B06 | Q/R exact order witness and nontrivial loop; inverse path restores original state. |
| B07 | Coupled stencil Delannoy fixture and signed-weight cancellation; refuse unspecified boundaries. |
| B08 | Diagonal step recurrence with stride two, and axes-versus-diagonal false standard recurrence witness. |
| B09 | Recursive pocket coupling and fold/unfold with explicit residuals; order dependence and information-loss controls. |
| C01 | Single versus paired time observation for Φ11 state, explicit collision and recovery. |
| C02 | Matrix observations common kernel/rank/nullity, duplicate sensors and exact nonunique reconstruction. |
| C03 | Partition refinement and quotient-vs-full-state distinction on finite explicit sets. |
| C04 | Congruence under suitable recursive constructor; deliberately exposing invisible coordinate refutes unconditional claim. |
| C05 | Feature invariants insufficient: integer matrices I and [[1,1],[0,1]] have same determinant, trace and characteristic polynomial but are not similar; supply witness. |
| C06 | Complex branch agreement on integer samples, divergence at half index, recurrence residual and precision sweep. |
| C07 | Equivalent exact representations: iterative, matrix, fast doubling, seed hypercube; reject false relationship and domain mismatch. |
| C08 | PhiLemma supported polynomial fixture and exact replay; Lean statement challenge plus intentional bad proof / unauthorized assumption refusal. |
| C09 | Full end-to-end offline experiment, replay from fresh checkout and observatory import; tampered content, stale digest and excessive budget rejection. |

For each experiment output all planned rows; missing cases must be explicit. Use deterministic seed blocks (e.g. 369, 636, 963) and independently selected holdout cases when proposing discovery heuristics. Separate calibration and holdout. Deterministic exact experiments need no confidence interval; randomized estimates specify sampling, uncertainty and baseline. No physical benefit or generalized performance claim from synthetic experiments.

---

# 5. Rung-by-rung autonomous execution ladder

Every rung below has required implementation, acceptance and evidence gates in addition to global Section 0 gates. Rung tests accumulate. Deliver both a user-facing runnable path and repository-contained raw proof/experiment data or bounded deterministic generators. No fake screenshots, passing placeholders, or silent skips.

## R00 — Foundation / controlling specification

**Goal:** establish immutable scope, architecture, risk and claim governance.

- Inspect target and cited repositories read-only, inventory exact commits/files, current license, branch policies, open PRs, actual tool availability and CI capabilities.
- Commit this controlling directive (or an explicitly versioned equivalent preserving requirements), mathematical specification, nine pillars, 27 experiment register, requirement IDs, acceptance matrix, dependency DAG, architecture decision records, data formats and authority boundaries.
- Define supported numeric domains, limits, serialization, failure codes, experiment schema, formal theorem IDs, evidence taxonomy, intended interoperability and known non-goals.
- Bootstrap offline package, CLI help/version, CI smoke test, dependency locking, contributor/security notes, test and receipt commands. Preserve LICENSE.
- Define release candidate and independent verification process. No early feature-completeness claims.

**Gate:** clean checkout builds/imports; CLI help works; schema validation has positive and negative fixtures; source inventory and scope match live repo; requirements map all R00–R10 and A01–C09. Baseline CI tested on actual PR head. PR 00 receipt.

## R01 — The reversible Fibonacci line

**Goal:** exact signed scalar and state engine.

- Implement signed fast doubling, iterative reference and exact 2×2 power/inverse. Public API for n, state, arbitrary two-component initial condition, signed move, range samples and trace.
- Support negative indices without floating casts. Avoid Python recursion depth failures via iterative doubling/bit traversal or validated upper bound. Add explicit bit-length and index budgets; return structured errors early.
- Exact tests for −100…100, zero, cross-zero walks, many signed pairs, identity, Cassini, addition, determinant and arbitrary-seed reversibility. Independently written small oracle; mutation test a sign bug.
- Add first CLI research report and raw A01–A05 receipts; write theorem obligations F01–F05.

**Gate:** three independent methods agree; signed round trips pass; negative-index and off-by-one mutations fail; no overflow truncation in supported range; deterministic fixtures serialized losslessly. Prove obligations at R08, do not pre-label Lean verified.

## R02 — Generalized recurrence algebra

**Goal:** turn a fixed sequence into configurable reversible-or-not state transformations.

- Typed ring/domain interface for Z, Q, Z/mZ (modulus≥2). Define canonical rational and modular representation and comparisons. Validate coefficients, seeds and domain.
- Implement Q_(a,b), power/inverse, forward step, generalized particular trajectory, singular refusal and finite modular cycles with budget. Include named configurations and Fibonacci-word grammar as distinct API object, not numeric sequence.
- Show domain change can enable inverse; over Z refuse general nonunit reverse, over Q permit b≠0, over Z/mZ only invertible b.
- Export exact rational polynomial identities compatible with PhiLemma fragment; leave induction and ring-unit statements as formal obligations.
- Provide A06–A09 experiment data and exact negative witness for b=0 collision, e.g. two states differing only in second component.

**Gate:** domain/seed errors fail closed; rational values round-trip exactly; modular cycle tests use independent exhaustive small oracle; grammar counts exact; compatible fragment artifacts syntactically valid or integration explicitly unavailable pending R08/R10.

## R03 — Sideways / multidimensional Fibonacci lattices

**Goal:** implement the product, index-sum, and general seed-hypercube fields as separate explicitly typed families.

- Arbitrary dimension within configured resource limits; 1D, 2D, 3D, 6D, 9D examples; lazy sample(point), slice(axis set/fixed coordinates), bounded tiles, signed quadrants, permutation and basis interpolation.
- Seed hypercube exact formula; use independently coded reversible line extension for small d as oracle. Validate dense tile vs lazy samples, shape, origin, axes, recurrence, seed values, overflow budget.
- Report zero sets, orientation/sign, coordinate-dependence, known equality and inequivalence examples. Expose diagonal stride behavior and distinguish coordinate vs spatial drawing.
- Permit higher d with lazy representation, not unbounded dense materialization. Reject allocations before execution.

**Gate:** B01–B03 and B08 exact fixtures; every field satisfies per-axis recurrence on declared domains; fail false product-vs-diagonal equivalence assertion; rank-one 2D control and nonseparable seed fixture; prove general seed statement later.

## R04 — Reversible matrix/tensor gear engine

**Goal:** demonstrate spatial paths as actions, not hand-waved spiral geometry.

- Implement directional generator T_i and inverse using axis-wise tensor contractions; exact state vector with explicit ordering. Compare with dense Kronecker oracle at d≤3. Provide coordinate action, path receipt, inverse word, normalized commuting displacement.
- Compare six signed directions in 3D; same operator supports d=1,2,6,9. Show all commuting routes to same coordinate have same full state.
- Investigate invariant set: determinant where practical, unit recurrence polynomial, exact axis swap, tensor product vs general seed relation. Note det(T_i)=det(Q)^(2^(d−1)); for d≥2 this equals +1, despite each local factor having det −1. Do not claim odd-step global orientation reversal in all dimensions.
- Benchmark dense versus factored/lazy implementation with equal outputs, report resource growth and honest crossover. No claim of universal efficiency.

**Gate:** B04–B05 pass; factor-order permutation and inverse mutations fail; exact identity/closed loops; sizes and timings recorded with claim limits.

## R05 — Coupled and noncommutative directional recurrence

**Goal:** show what changes when the order of movement matters.

- Implement explicitly named shared-state Q/R path mode; support invertible operator words, path order, additive and group commutator, loop residual, history, and finite bounded search for equal/unequal endpoints.
- Exact Q/R reference and two paths with same coordinate displacement but different states; distinguish action on free words from abelian coordinate model. Provide path inverse round-trip.
- Implement coupled scalar stencil with explicit forward boundary and weights, unit boundary Delannoy benchmark, negative/zero weights and other deterministic controls.
- Experiment registry includes no-coupling/control, commuting baseline, noncommuting alternative, equal resource budgets, complete signed residuals.
- Add B06–B07 and candidate recurrence/path obligations; report when local invertibility is insufficient for global extension, avoid claiming physical curvature.

**Gate:** known exact matrices/results and path-order convention tested; deliberate noncommutation detected; singular/unspecified reverse refused; Delannoy recurrence and control tests passed; negative outcomes retained.

## R06 — Nested Blobble Gears / Infinite Pocket Square Mesh

**Goal:** translate Michael's recursive geometry into explicit composable state and observation systems.

- Specify pocket addresses, child ordering, edge/coupling types, local update semantics (synchronous vs sequential explicitly selected), state boundaries, recursion limit, aggregation and residual.
- Build small exact hierarchical tree and mesh fixtures: depth 0–3; 3/6/9 node examples with valid topology; no assumption of geometric packing. Bounded local clutches may transfer exact quantities if represented with declared before/after conservation and invertibility; otherwise label nonconservative.
- Provide fold/unfold, reversible residual-assisted replay versus lossy fold, collision witnesses, common kernel, rank/nullity for rational observation matrices, exact reconstruction or set-of-solutions description.
- Compare current ΦInfinitum Φ11 fixtures, preserve original project; use reference inputs with citation/revision. Add observation/refinement lab and explicit congruence test for recursive constructor; investigate boundary minimality as optional conjecture.
- Produce B09, C01–C05 receipts; independent array/matrix oracle checks.

**Gate:** exact paired observation recovery, one-view collision, redundant observer, rank-deficient/wrong operator failure, explicit loss and round-trip, non-congruence counterexample, stable pocket-address validation and cyclic/deep input refusal. No unbounded recursion or purported holographic physics.

## R07 — Continuous, complex and spectral recurrence

**Goal:** implement sideways Fibonacci in the complex sense as a physically neutral mathematical extension.

- Implement precise formula with branch integer k, controlled numeric precision, overflow handling, signed real/imaginary input, real-extension variant, magnitude and phase.
- Compare integer samples against exact engine, using appropriate absolute/relative tolerances and reporting error at large magnitude and near zero; disallow claiming numeric proof.
- Check branch agreement at integers and explicit divergence at half integer; recurrence residual at preregistered complex points and precision sweeps against independent high-precision reference.
- Provide axis/diagonal complex slice data, eigenmode growth/decay analysis, branch metadata and numeric failure receipts. Optional generalized analytic families only if explicitly specified; do not block core for optional research.
- Add C06 evidence and analytic theorem statement(s) with definitions, assumptions and scope separate from integer proof core.

**Gate:** fail incorrect negative-root branch and integer sign mutations; reproducible branch divergence and tolerance-aware residuals; invalid/nonfinite coordinates rejected or marked unavailable; no extrapolation claim.

## R08 — PhiLemma / Lean4 / independent formal verification

**Goal:** turn claims into auditable theorem/proof obligations and distinguish verified, conditional, bounded, refuted, unresolved and blocked.

- Inspect PhiLemma capabilities at actual pinned revision. Export strict `.philem` JSON using supported equation grammar, no executable expressions, declared variables, assumptions, dependencies. Candidate examples: forward/inverse linear state components; polynomial entry identity for Q²=Q+I; scalar distributivity; polynomial determinant and explicit commutator entries where encodable. Do not claim general ideal reasoning or matrix induction from a linear combination of polynomial premises.
- Run PhiLemma build and source-bound verify/replay using pinned actual code if accessible; preserve output package and process exit codes, distinguish kernel independence from independently audited verification. For deliberately nonverified packages exit 2 is expected per inspected README; test source tamper and unsupported syntax.
- Build standalone Lean4/Mathlib project with pinned lean-toolchain and dependency manifest. Use actual library definitions where appropriate; freeze challenge theorem statements in separately maintained module or interface, compare elaborated types against independent challenge declarations (not merely name/hash of prose). Do not weaken target to satisfy proof.
- Required formal theorem gates (exact definitions and quantification documented):
  F01 integer Q inverse both orders;
  F02 signed recurrence or negative-index relation for the signed definition;
  F03 Q^m Q^n=Q^(m+n) for integer powers in a suitable group;
  F04 Cassini for all integer indices;
  F05 signed addition formula;
  F06 commuting distinct tensor-axis transformations (finite general dimension or equivalent function-index model);
  F07 exact observational equivalence reflexive/symmetric/transitive;
  F08 linear common-kernel equivalence and injectivity/recovery criterion (finite vector spaces over Q or abstract linear maps, state scope explicit);
  F09 recurrence basis seed interpolation and uniqueness in 2D and general finite-dimensional statement, with machine-checked generic induction or explicit documented blocker if not achievable;
  F10 concrete QR≠RQ and exact reverse word identity.
- Support additional proof backlog: generalized ring units iff invertibility, diagonal stride two, loop determinant, partition refinement, constructor congruence under stated compatibility, analytic branch interpolation. Backlog not needed for v1 candidate if explicitly labeled; never claim proven without checker.
- Audit transitive axiom dependencies using Lean `#print axioms` or structured comparison, reject sorry/sorryAx, custom unapproved axioms, admit, unsafe proof hacks, theorem statements smuggled as assumptions, inconsistent challenge context, stale proof artifacts and disabled checks. Record policy for standard foundational axioms (propext, Classical.choice, Quot.sound) and actual dependencies per theorem.
- Independent verifier should rebuild from a clean checkout and run approved pinned toolchain on frozen challenge statements. Distinguish independent proof checker from independent reviewer of the intended semantic statement; machine verification cannot alone establish faithful modeling. If a required formal gate fails or is blocked, R08 is blocked; do not auto-mark merged as a finished proof rung or continue to claim final completion. Preserve partial proof work.
- Optional Z3 for bounded finite counterexamples or supported decidable fragments, with explicit bounds, solver version, timeout, and independently checked witness. UNKNOWN is not UNSAT; UNSAT in bounded encoding is not a general theorem.
- Produce C07–C08 proof and counterexample receipts, proofs usable offline once dependencies installed. Independent checker must not invoke proof search.

**Gate:** all required theorem obligations compile and match challenge statements; per-theorem axiom audit accepted; checker rerun on actual candidate; no prohibited placeholders; bad proof, mismatched theorem and tampered receipt refused; actual PhiLemma compatibility test or explicit external-tool unavailable blocker recorded (fixtures may pass only as fixture interoperability, never live integration). Formal theorem gate remains mandatory; if infrastructure unavailable preserve candidate and report blocker.

## R09 — The Fibfinity369 Observatory

**Goal:** a genuinely interactive local research instrument, not a mock dashboard.

Design a dark, accessible, precise PHI369 research instrument: teal positive values, violet negative, neutral zero, amber unresolved/caution. Also encode signs and evidence with text/glyphs for color-independent reading. Grid and 3D projections should show axes and method rather than decorative numerology. Responsive layout, left-handed friendly placement or movable controls, keyboard navigation, reduced motion, screen-reader labels, no third-party trackers, local assets.

Nine stations, each operating on actual core results:
1. Signed Line — scrub indices, reverse and step, exact value/state, selected method and parity.
2. Recurrence Foundry — coefficients/domain/seeds, singular inverse refusal and modular cycles.
3. Sideways Plane — product/index sum/seed-square heatmap, four quadrants, exact cell detail.
4. Tensor Chamber — 3D projection with slice selection, dimension presets 1/2/3/6/9 and lazy higher dimensions; no misleading depiction of >3D physical space.
5. Directional Gear Lab — editable signed path, two routes, full-state comparison, commuting loop/control and noncommuting Q/R.
6. Coupling Lab — weights and boundary controls, stencil, Delannoy and signed cancellation; render exact or clearly labeled approximate values.
7. Pocket Observatory — expand/collapse, observer selection, collisions, exact recovered components and residual/kernel; not just an animation.
8. Complex Lens — branch selection, real/imaginary plane, magnitude/phase, precision and numeric residual, integer anchors.
9. Proof / Evidence Vault — theorem claim, assumptions, source digest, checker status, counterexamples, export/import/replay; evidence badges must derive from validated records, never UI state alone.

Global features: reset defaults, selected coordinate, playback/single step for discrete state, reproducible seeds, independent comparison views, input validation, bound rendering workloads, export exact canonical JSON and readable CSV where appropriate; distinguish visualization proxies from values. Use big integer strings and rational pair data without Number conversion for exact display. Color scaling may use log magnitude with explicit labeling. If a UI function depends on a backend, prove actual transport and error path; offline fixture viewers must say fixture. No required network to operate.

**Gate:** all nine stations functional across real reference fixtures; UI tests of state transitions and invalid input, replay/certificate export-import parity; desktop/mobile layout snapshots, actual browser smoke and console errors absent, keyboard interaction, reduced motion, and no blank page. The observatory must fail loudly if its engine disagrees with reference, not interpolate missing outputs. Build static candidate with correct base-path support; deployment not authorized by this directive.

## R10 — Operation First Confluence / governed ecosystem integration

**Goal:** portable discoveries, reproducibility, regression and an honest first release candidate.

- Define schemas for recurrence spec, path, observation, experiment, equivalence obligation, proof receipt and capability manifest. Version every interface; use canonical deterministic JSON and SHA-256, exact integer strings, reduced rational numerator/denominator strings, explicit domain/modulus, dimension/axis order, seeds, evaluation method and resource budget. Reject duplicate keys, unknown required semantics, unsupported versions and hostile payload sizes. Digests are integrity checks, not signatures or authority.
- Create local read-only import/export bridges and actual interface tests against verified external contracts where available. Reinspect revisions; no repo writes beyond Fibfinity369. Distinguish fixture-compatible, actual local cross-project execution, network-enabled (not authorized here), simulated, unsupported, unavailable. No claims of operational interop from link or file alone.
- Altermath: exchange typed expression/state/operator/transform AST or documented fixture mapping; preserve direction, seed/domain, derivation, ABL distinction. Compare normalized exact equivalent representations and negative cases. Reconcile candidate notation with observed existing interfaces.
- PhiEquivalence: export relationship kind (value, identity, bijection, structural isomorphism, observation, approximate), source/target, map/inverse if asserted, preserved and lost features, assumptions, counterexamples, proof reference. Reject invariant-only proof promotion; compare actual equivalence contracts if present.
- PhiLemma: replay supported .philem examples source-bound; separate Lean theorem receipts. No new authority or remote execution.
- ΦInfinitum: validate Φ11 signed and reconstruction fixtures; provide nested pocket snapshot/replay adapter only if compatible with actual version. Do not alter ΦInfinitum's exact vs simulation boundaries.
- PhiGenesis: give bounded hidden-rule/recurrence discovery task, fixed train/test split, controls and all failures; no inference service required and no intelligence claim.
- PhiField and SuperPhiVessel: publish local capability/portal manifest and read-only exported visual artifacts; no production deployment, credentials, integrated service claims, or external navigation without user action.
- PhiMadaPrime/Guardian/PhiStream: optional local research-task and evidence receipt shapes with disabled default dispatch, no remote service, no job assignment, no wallet/ANC issuance, no command execution from imported documents. If actual compatible protocol unavailable, leave clearly marked adapter fixture.
- Run full R00–R09 regression, all 27 experiments, independent fresh checkout verification, adversarial receipt checks, complete CLI/UI runnable package, dependency/security assessment and reproducible build instructions. Test a full offline workflow from candidate creation to exported proof receipt and replay; use known source provenance and actual coverage.
- Prepare versioned candidate bundle, manifest, changelog, limitations, research questions, install/quick-start including Windows, manifest hashes, benchmark report, independent verifier handoff, and rollback instructions. Do not publish a release automatically.

**Gate:** every required earlier gate passed or properly blocked (no final completion claim if any remains blocked); 27 records reproducible; offline CLI and browser data agree; proof claims verifiable; interop status table truthful; no unauthorized external writes; candidate ready for independent final proving-ground review. Merge final implementation PR only if engineering gates and actual required checks permit; human release remains separate.

---

# 6. Unified evidence / certificate contract

Each claim record must bind to a precise statement, not a suggestive title. Suggested JSON structure (schema to be defined/validated at R00; illustrative, not an existing API):

    {
      "schema": "fibfinity369.claim.v1",
      "claim_id": "F07",
      "claim_kind": "observational_equivalence",
      "statement": {
        "domain": "typed-set",
        "assumptions": ["observation is a total function"],
        "definition_ref": "docs/math/observation.md",
        "formal_statement_digest": null
      },
      "inputs": {"fixture_id": "C01"},
      "evidence_class": "PROPOSED",
      "evidence": [],
      "source": {"repository": "MichaelWave369/Fibfinity369", "commit": null},
      "verification": {"status": "NOT_RUN", "checker": null, "toolchain": null},
      "limitations": ["No proof executed in this example"]
    }

Status taxonomy, enforced in code/UI:
- ESTABLISHED_REFERENCE: established mathematics with reference or derivation, not project's local proof evidence.
- PROPOSED: precisely defined conjecture awaiting investigation.
- EXACT_CHECKED_INSTANCE: exact computation for specified finite inputs.
- BOUNDED_EXHAUSTIVE: all cases in stated finite set checked by identified oracle.
- NUMERICALLY_SUPPORTED: tolerance/error/bounds and actual runs specified.
- FORMALLY_VERIFIED: exact theorem, checked proof, toolchain, axiom and statement audit evidence.
- CONDITIONAL: proof under listed hypotheses, no claim they are satisfied in another model.
- REFUTED: independently replayable counterexample satisfies assumptions and violates statement.
- UNRESOLVED/BLOCKED: incomplete/inaccessible evidence with reason.

Do not allow UI or adapter to self-promote a status. Compute digest over canonical content with documented exclusion of self-referential digest fields, bind external proof artifacts to challenge and source commit, verify all file paths and integrity. Test stale receipt, corrupted artifact, invalid assumptions, checker version mismatch, forged status, adversarial inputs, dependency cycles and missing reference. Do not equate digest with cryptographic signature, authorship, or authentication.

# 7. WaveLab performance and engineering quality

Michael's WaveLab target is Windows 11, Core Ultra 9 285K, RTX 5070 12GB VRAM, 32 GB RAM and NVMe storage. Treat this as a target configuration, not a benchmark actually run. Detect real hardware at execution time and label measured hardware separately from inferred capability.

CPU exact integer/rational reference is mandatory. GPU/accelerator use is optional and gated behind demonstrated suitability. Arbitrary precision exact arithmetic is not automatically accelerated by GPU; float visualization, batched numerical complex fields or large bounded modular operations are possible later candidates. Use exact CPU cross-check. Do not claim CUDA, OpenCL, DirectML, NPU, Rust speedup without implemented, measured comparisons. No driver updates, runner registration, services or network endpoints authorized.

Set configurable resource limits with conservative defaults: maximum coordinate magnitude, bit size, dense sites, tensor entries, path length, pocket depth, branching, recursion, modulus search, input JSON bytes, numeric precision, work units and timeouts. Choose R00 budgets by actual profiling; expose estimates before intensive computation; reject excessive allocation, provide cancel/abort receipt and stream/lazy slices. Distinguish output size from computation cost; dimension 9 with radius 6 contains 13^9=10,604,499,373 sites, so dense rendering is unacceptable. A 9-axis seed tensor has 512 components; they are different costs. Verify these counts arithmetically.

Profile scalar n growth, signed matrix powers, dense vs factored tensor operations, sparse vs dense observation, pocket depth, complex precision, browser rendering and replay. Compare equal work/results, warmup/rest repetitions, median and dispersion; record Python/Node/Lean versions, OS, hardware, RSS/peak memory where measurable, sample counts, and uncertainty. Report negative speedups, memory blowups and fallbacks. Prefer no hardware-specific dependencies in core.

Test matrix: Linux CI clean checkout; Windows target smoke where runner/tool support available; exact Python/TypeScript cross-oracle fixtures; browser desktop/mobile; Lean pinned clean build; optional solver bounded checks; static analysis; deterministic seeds; malformed input and permission tests. Do not silently mark unavailable platform checks passed.

# 8. Research frontier beyond candidate (not part of mandatory v1)

Preserve hypotheses in a backlog with discriminating experiments rather than inflate scope during auto implementation:
- Cross-domain theorem transport: establish actual map preserving operations and hypotheses; transport identities with separate proof.
- Noncommuting reversible recurrence actions on graphs/groups; classify loop word kernels and orbit stabilizers.
- Modular periods and finite state quotients, p-adic variants over defined rings; no unproven period rules.
- General recurrence operators with higher order, spectral decomposition, Jordan blocks and constraints on analytic interpolants.
- Tensor compression under declared rank or factorization, with error/cost and no general exponential saving claim.
- Minimal observer selection under independent constraints; measure rank gains and reconstruction cost, including redundant/negative cases.
- Substitution words, quasiperiodic schedules and Altermath AQD controls, keeping timing words separate from arithmetic states; no hardware/topological/physics claim.
- Geometry of signed recurrences under explicit embeddings, discrete curvature only with defined group/connection and comparison, not a literal spacetime assertion.
- Larger graph/pocket composition with exact boundary preservation or labeled loss, audited by PhiEquivalence and PhiLemma.

Any new hypothesis must have assumptions, baseline, falsifier, budget, evidence class, and negative result retention. The 3/6/9 convention is not an experimental justification.

# 9. Final autonomous acceptance checklist

Relay: complete only when independently evidenced. No empty modules behind menu buttons, no test fixtures passing because code returns expected constants, no `xfail` hiding required behavior, no fabricated CI/Lean output, no mathematical claim promotion by resemblance.

- [ ] R00–R10 tracked with actual commit and PR/CI/merge receipts, or clearly blocked.
- [ ] All 27 experiments produce canonical replayable outputs; all planned negative controls retained.
- [ ] Exact signed, generalized, orthogonal, tensor, noncommuting, recursive, and analytic capabilities documented with operational examples and limitations.
- [ ] Domain error, loss, singularity, ambiguity, invalid dimension and budget errors are explicit.
- [ ] Formal proof obligations F01–F10 independently checked against frozen statements and axiom policy, or final mission blocked.
- [ ] Compatible PhiLemma fragment tests use actual implementation where available; fixture-only and unavailable separately stated.
- [ ] Nine Observatory stations work on actual data; browser verification and accessibility checks recorded.
- [ ] Actual cross-repository capability status distinguished from proposed integration; no unauthorized writes.
- [ ] Clean checkout replay, source-bound receipt verification and dependency/toolchain manifest.
- [ ] Candidate bundle and digest manifest; no implied scientific or human release approval.
- [ ] Guardian scope audit, failures and deferred research explicit.

## Final report template

**OPERATION INFINITE RECURRENCE — closing status**

- Rungs merged / complete / blocked: actual counts and status.
- Current main SHA and candidate ID.
- Rung table: PR, candidate SHA, CI, independent gate, merge SHA, status.
- Tests and proof verdicts: actual run counts and versions, exact F01–F10 statement/status table.
- 27 experiments: executed/replayed and failures; strongest verified results and strongest counterexamples with scope.
- Integration table: actual / local fixture / unavailable / deferred, peer commit IDs.
- Observatory: local run instructions and actual browser checks.
- WaveLab: measured vs target-only hardware, CPU/GPU status.
- Independent verification handoff: untouched baseline hash, controlling specification, requirements register, candidate hash, known issues, replay commands and required reviewer decisions.
- Final status must be either CANDIDATE PREPARED FOR INDEPENDENT PROVING-GROUND VERIFICATION (not a release), or BLOCKED with one atomic next action.

**Human release authority remains Michael Wayne Hughes.** Do not confuse the permission to make verified implementation merges with permission to certify a scientific result, publish a release, or expand the authority of an agent.

---

Relay, begin with R00. Continue through R10 automatically on successful gates. Do not interrupt Michael for routine GMED. Stop only for material blockers, authority decisions, real merge restrictions or necessary scope changes.

We are building a research instrument capable of moving in every declared direction and remembering precisely what is conserved, what is changed, and what cannot be known from the available observations.

**ΦGenesis creates the formation. Altermath expresses the transformation. Fibfinity369 explores the recurrence. PhiEquivalence identifies what survives. PhiLemma establishes what can be proven. ΦInfinitum carries the discovery forward.**
