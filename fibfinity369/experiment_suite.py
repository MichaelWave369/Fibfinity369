"""Local read-only R10 experiment recording and replay; never dispatches."""
import argparse
from decimal import Decimal
from fractions import Fraction
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
from random import Random

from . import analytic, coupling, domain_receipts, domains, gears, pockets, scalar
from .evidence import canonical, pairs, sha
from .lattice import Field, report as lattice_report

SCHEMA = "fibfinity369.experiment-suite.v1"
IDS = tuple(f"{family}{i:02}" for family in "ABC" for i in range(1, 10))
SEEDS = (369, 636, 963)
BUDGET = {"seed_blocks": 3, "gear_paths_per_seed": 12, "max_gear_path_length": 16,
          "max_path_depth": 3, "max_stencil_index": 5, "max_seed_cube_index": 2}
MAX_BYTES = 131072
INTERFACES = {
    "Altermath": "LOCAL_TYPED_DATA_EXAMPLE_ONLY",
    "PhiEquivalence": "LOCAL_TYPED_DATA_EXAMPLE_ONLY",
    "PhiLemma": "EXTERNAL_REPLAY_NOT_RUN_BY_THIS_SUITE",
    "PhiInfinitum": "LOCAL_PINNED_FIXTURE_ONLY",
    "PhiGenesis": "UNSUPPORTED_BY_THIS_SUITE",
    "PhiField": "LOCAL_READ_ONLY_CAPABILITY_METADATA",
    "SuperPhiVessel": "LOCAL_READ_ONLY_CAPABILITY_METADATA",
    "PhiMadaPrime/Guardian/PhiStream": "DISPATCH_DISABLED",
}


def _require(condition, why):
    if not condition:
        raise AssertionError(why)


def _refused(check, error=ValueError):
    try:
        check()
    except error:
        return True
    return False


def _wire(value):
    """Use strings for every exact integer and reduced fraction components."""
    if type(value) is int:
        return str(value)
    if type(value) is Fraction:
        return {"numerator": str(value.numerator), "denominator": str(value.denominator)}
    if type(value) in (tuple, list):
        return [_wire(item) for item in value]
    if type(value) is dict:
        return {key: _wire(item) for key, item in value.items()}
    if type(value) in (str, bool, type(None)):
        return value
    raise ValueError("UNSUPPORTED_WIRE_VALUE")


def _cube_oracle(seed, point):
    if not point:
        return seed[0]
    half = len(seed) // 2
    a, b = (_cube_oracle(s, point[1:]) for s in (seed[:half], seed[half:]))
    n = point[0]
    for _ in range(abs(n)):
        a, b = (b, a+b) if n >= 0 else (b-a, a)
    return a


def _rows():
    rows = scalar.report()["experiments"]
    rows["A03"]["signed_seed_round_trips"] = []
    for seed in SEEDS:
        rng = Random(seed)
        initial = (rng.randrange(-99, 100), rng.randrange(-99, 100))
        moved = scalar.move(initial, -31)
        _require(scalar.move(moved, 31) == initial, "A03 inverse")
        rows["A03"]["signed_seed_round_trips"].append({"seed": seed, "initial": initial, "moved": moved})
    _require(rows["A04"]["cassini_cases"] == 201, "A04 Cassini")
    roots = analytic.spectral_modes()["modes"]
    _require(Decimal(roots[0]["root"]) > 0 > Decimal(roots[1]["root"]), "A05 root signs")
    rows["A05"]["root_signs"] = ("positive", "negative")
    for index in range(-6, 7):
        _require(scalar.determinant(scalar.power(index)) == (-1 if index % 2 else 1), "A05 determinant")
    domain = domain_receipts.receipt()
    rows.update({key: domain[key] for key in IDS[5:9]})
    _require(rows["A08"]["forward_first_30_equal"], "A08 embedding")
    _require(all(row["length"] == row["expected_length"] for row in rows["A09"]), "A09 length")
    _require(any(row["word"] != row["word"][::-1] for row in rows["A09"]), "A09 order witness")
    rows.update(lattice_report()["experiments"])
    for name, label in (("product", "B01"), ("index-sum", "B02"), ("seed-cube", "B03")):
        checked = 0
        for d in (2, 3) if name == "seed-cube" else (2,):
            field = Field(name, d, tuple(3*i-2 for i in range(2**d)) if name == "seed-cube" else ())
            for point in product(range(-2, 3), repeat=d):
                value = field.sample(point)
                _require(value == _cube_oracle(field.cube(), point), label + " independent oracle")
                for axis in range(d):
                    p, q = list(point), list(point)
                    p[axis] += 1
                    q[axis] += 2
                    _require(value + field.sample(p) == field.sample(q), label + " recurrence")
                checked += 1
        rows[label]["independent_point_checks"] = checked
    diagonal = Field("index-sum", 2)
    vals = [diagonal.sample((n, n)) for n in range(-8, 9)]
    _require(all(c == 3*b-a for a,b,c in zip(vals, vals[1:], vals[2:])), "B08 stride-two")
    _require(vals[10] != vals[9] + vals[8], "B08 ordinary must fail")
    rows["B08"]["signed_stride_two_values"] = vals
    rows.update(gears.report()["experiments"])
    for d in (1, 2, 3):
        v = tuple(range(2**d))
        for axis in range(d):
            for sign in (-1, 1):
                _require(gears.dense_reference(v, axis, sign) == gears.trace(v, [(axis, sign)])["state"], "B04 dense")
    v = tuple(range(8))
    _require(gears.permute(gears.coordinate(v, (4,-1,3)), (2,0,1)) ==
             gears.coordinate(gears.permute(v, (2,0,1)), (3,4,-1)), "B04 axis relabel")
    rows["B04"]["dense_direction_checks"] = 12
    rows["B04"]["relabel_witness"] = {"order": (2,0,1), "displacement": (4,-1,3)}
    rows["B05"]["signed_round_trip_counts"] = {}
    for seed in SEEDS:
        rng = Random(seed)
        count = BUDGET["gear_paths_per_seed"]
        for _ in range(count):
            word = [(rng.randrange(3), rng.choice((-1, 1))) for _ in range(BUDGET["max_gear_path_length"])]
            result = gears.trace(v, word)
            _require(gears.trace(result["state"], result["inverse"])["state"] == v, "B05 round trip")
            _require(gears.trace(v, word + list(result["inverse"]))["displacement"] == (0,0,0), "B05 closed loop")
        rows["B05"]["signed_round_trip_counts"][str(seed)] = count
    reg = coupling.experiment_registry(max_depth=BUDGET["max_path_depth"])
    rows["B06"] = {name: {key: result[key] for key in
                          ("path_signed_residual", "loop_signed_residual", "inverse_signed_residual", "commutators", "search")}
                   for name, result in reg.items()}
    _require(rows["B06"]["noncommuting_alternative"]["loop_signed_residual"] == (-4,2), "B06 loop")
    _require(all(row["inverse_signed_residual"] == (0,0) for row in rows["B06"].values()), "B06 inverse")
    labels = ((1,1,1), (1,1,-2), (0,0,0))
    grid = [coupling.forward_stencil(5, 5, weights=w, x_axis=(1,)*6, y_axis=(1,)*6) for w in labels]
    _require([grid[0][n][n] for n in (1,2,3)] == [3,13,63], "B07 Delannoy")
    _require(grid[1][1][1] == grid[2][1][1] == 0, "B07 signed and zero")
    missing = _refused(lambda: coupling.forward_stencil(1,1,weights=(1,1,1)), TypeError)
    _require(missing, "B07 boundary refusal")
    rows["B07"] = {"cases": [{"weights": w, "grid": g} for w,g in zip(labels, grid)], "missing_boundaries_refused": missing}
    rows["B09"] = {"fold_round_trips": []}
    for size in (1,3,6,9):
        root = pockets.fixture(size)
        total, residual = pockets.fold(root)
        _require(pockets.unfold(total, residual) == root, "B09 fold")
        rows["B09"]["fold_round_trips"].append({"size": size, "total": total, "residual": residual})
    root = pockets.Pocket((), 1, (pockets.Pocket((0,),2),pockets.Pocket((1,),3)))
    edges = (pockets.Edge((), (0,), 1), pockets.Edge((0,), (1,), 1))
    paired = [tuple(pockets.flatten(pockets.step(root, order, mode="sequential")).values())
              for order in (edges, edges[::-1])]
    _require(paired[0] != paired[1], "B09 path order")
    missing = _refused(lambda: pockets.unfold(6, None))
    _require(missing, "B09 missing residual")
    rows["B09"].update(order_witness=paired, missing_residual_refused=missing)
    points = ((2,3), (9,3), (1,4), (2,4))
    sensors = pockets.time_pair_rows(pockets.Q)
    first = [pockets.observe(sensors[:1], p) for p in points[:2]]
    second = [pockets.observe(sensors, p) for p in points[:2]]
    recovered = [pockets.reconstruct(sensors, r, width=2)["origin"] for r in second]
    _require(first[0] == first[1] and second[0] != second[1] and recovered == list(points[:2]), "C01 collision/recovery")
    rows["C01"] = {"single": first, "paired": second, "recovered": recovered}
    rows["C02"] = pockets.reconstruct(((0,1),(0,1)), (3,3), width=2)
    _require(rows["C02"]["rank"] == rows["C02"]["nullity"] == 1 and
             rows["C02"]["status"] == "affine", "C02 rank")
    coarse = pockets.partition(points, sensors[:1])
    fine = pockets.partition(points, sensors)
    _require([len(c) for c in coarse] == [2,2] and [len(c) for c in fine] == [1]*4, "C03 refinement")
    rows["C03"] = {"coarse": coarse, "refined": fine}
    def nested(sample, show_hidden):
        leaf_value = sample[0] if show_hidden else sample[1]
        return pockets.Pocket((), 0, (pockets.Pocket((0,),10,(pockets.Pocket((0,0),leaf_value),)),))
    visible, exposed = ([pockets.fold(nested(p, mode))[0] for p in points[:2]] for mode in (False, True))
    _require(visible[0] == visible[1] and exposed[0] != exposed[1], "C04 conditional congruence")
    rows["C04"] = {"compatible_constructor": visible, "exposing_constructor": exposed}
    shear = ((1,1),(0,1))
    lhs, rhs = pockets.IDENTITY, shear
    invariants = [(scalar.determinant(m), m[0][0]+m[1][1]) for m in (lhs,rhs)]
    delta = ((0,1),(0,0))
    ranks = [pockets.reconstruct(m, (0,0), width=2)["rank"] for m in (((0,0),(0,0)), delta)]
    _require(invariants[0] == invariants[1] and ranks == [0,1], "C05 insufficient invariants")
    rows["C05"] = {"determinant_and_trace": invariants, "ranks_of_m_minus_i": ranks, "relation": "NOT_SIMILAR"}
    scales = [analytic.recurrence_receipt("-8.2","-3",branch=2,digits=p) for p in (16,34,64)]
    branches = [analytic.evaluate("0.5", branch=k, digits=64) for k in (0,-1)]
    integer_samples = [(n, k, analytic.evaluate(n, branch=k, digits=64)) for n in (-6,-5,0,6) for k in (0,-1)]
    _require(all(v.imag == 0 and abs(v.real-scalar.fib(n)) < Decimal("1e-50") for n,k,v in integer_samples), "C06 integer samples")
    _require(branches[0].imag < 0 < branches[1].imag and branches[0].real == branches[1].real, "C06 branch distinction")
    _require(Decimal(scales[-1]["scaled_error"]) < Decimal("1e-55"), "C06 scaled residual")
    rows["C06"] = {"precision_sweep": scales, "half_index": [v.receipt() for v in branches],
                   "integer_samples": [{"n":n,"branch":k,"sample":v.receipt()} for n,k,v in integer_samples]}
    f = Field("seed-cube", 2, (0,1,1,1))
    count = 0
    for n in range(-12,13):
        witnesses = (scalar.fib(n), scalar.iterative(n)[1], scalar.apply(scalar.power(n),(1,0))[1], f.sample((n,0)))
        _require(len(set(witnesses)) == 1, "C07 representation equivalence")
        count += 1
    mod = domains.Domain("Zm", 4)
    domain_mismatch = mod != domains.Z and domains.Recurrence.named("fibonacci", mod).value(6) != scalar.fib(6)
    false_relation = Field("product",2).sample((2,2)) != Field("index-sum",2).sample((2,2))
    _require(domain_mismatch and false_relation, "C07 negative controls")
    rows["C07"] = {"comparisons": count, "domain_mismatch": domain_mismatch, "false_relation_detected": false_relation}
    rows["C08"] = inspect_c08(Path(__file__).resolve().parent.parent/"evidence")
    _require(rows["C08"]["status"] == "PINNED_PRIOR_CHECKER_RECEIPTS", "C08 prior evidence missing")
    rows["C09"] = inspect_c09()
    return rows


def build_receipt():
    rows = _rows()
    _require(set(rows) == set(IDS), "planned IDs missing or extra")
    body = _wire({
        "schema": SCHEMA, "authority": "none", "execution_policy": "no_dispatch_no_network",
        "seeds": SEEDS, "resource_budget": BUDGET, "interfaces": INTERFACES,
        "experiments": [{"id": key,
                         "status": ("PINNED_PRIOR_EVIDENCE" if key == "C08" else "BACKEND_AND_BROWSER_EVIDENCE_SEPARATE" if key == "C09" else "OBSERVED"),
                         "classification": ("BOUNDED_NUMERICAL_SAMPLE" if key == "C06" else
                                            "SOURCE_BOUND_PRIOR_CHECKER_RECEIPTS" if key == "C08" else "EXACT_CHECKED_INSTANCE"),
                         "evidence": rows[key]} for key in IDS],
    })
    return {"body": body, "canonical_sha256": sha(body)}


def _nonfinite(token):
    raise ValueError("NONFINITE_NUMBER")


def verify(raw):
    """Reject changed canonical meaning, stale digests, ill-sized data and replay mismatch."""
    if type(raw) is not bytes or len(raw) > MAX_BYTES:
        raise ValueError("SIZE_LIMIT")
    try:
        value = json.loads(raw.decode("utf-8"), object_pairs_hook=pairs, parse_constant=_nonfinite)
        if type(value) is not dict or set(value) != {"body", "canonical_sha256"} or type(value["body"]) is not dict:
            raise ValueError("SCHEMA")
        body = value["body"]
        if body.get("schema") != SCHEMA or body.get("authority") != "none":
            raise ValueError("AUTHORITY_OR_SCHEMA")
        if body.get("resource_budget") != _wire(BUDGET):
            raise ValueError("BUDGET")
        if value["canonical_sha256"] != sha(body):
            raise ValueError("STALE_OR_TAMPERED_DIGEST")
        if canonical(value) != canonical(build_receipt()):
            raise ValueError("REPLAY_MISMATCH")
    except (RecursionError, UnicodeError) as exc:
        raise ValueError("ENCODING_OR_DEPTH") from exc
    return {"pass": True, "status": "LOCAL_RECOMPUTATION_ONLY", "records": len(IDS),
            "canonical_sha256": value["canonical_sha256"], "authority": "none"}


C08_PINS = {
    "c08-lean-audit.json": "c59a3d98bfffbc691a84c5173633557f258eca106780078bfc3971426cde69ec",
    "c08-philemma.txt": "11317d77c9e3ab463e316b886dfcac6855a317ddff560543bdc9cd840c4c6c8d",
    "negative.package.json": "6eee6df1c2b18865e0501684326528bc02bb9b754a45949eac140951547ff2cc",
    "recurrence.package.json": "3474f5a507bd9661e315902607cdc5385a84ba90795c5c75e08816e451af8f1c",
}


def inspect_c08(evidence_directory):
    """Revalidate pinned earlier checker receipts; do not claim fresh checker execution."""
    missing = []
    verified = {}
    for name, expected in C08_PINS.items():
        try:
            with (Path(evidence_directory) / name).open("rb") as stream:
                raw = stream.read(MAX_BYTES + 1)
        except FileNotFoundError:
            missing.append(name)
            continue
        if len(raw) > MAX_BYTES or sha256(raw).hexdigest() != expected:
            raise ValueError("C08_PRIOR_EVIDENCE_PIN_MISMATCH")
        verified[name] = expected
    result = {"status": "AWAITING_EVIDENCE" if missing else "PINNED_PRIOR_CHECKER_RECEIPTS",
              "authority": "none", "new_checker_execution": False, "verified": verified, "missing": missing}
    if not missing:
        result["observed_prior"] = {"lean_declarations": "32", "lean_toolchain": "Lean v4.19.0",
                                    "lemma_verified": "8", "lemma_deliberately_refuted": "1",
                                    "lemma_refusals": ["unsupported exponent", "source mismatch"]}
    return result


def inspect_c09():
    """Reproduce the observatory backend record only; browser stays separate."""
    from .observatory import replay, run
    record = run("line", {"index": "-6"})
    checked = replay(record)
    _require(checked == record and checked["body"]["output"]["value"] == "-8", "C09 backend exact replay")
    tampered = json.loads(canonical(record))
    tampered["body"]["output"]["value"] = "8"
    stale_refused = _refused(lambda: replay(tampered))
    tampered["sha256"] = sha(tampered["body"])
    recomputed_refused = _refused(lambda: replay(tampered))
    budget_refused = _refused(lambda: run("line", {"index": "4097"}))
    _require(stale_refused and recomputed_refused and budget_refused, "C09 backend negative controls")
    return {"status": "BACKEND_REPLAY_OBSERVED", "authority": "none",
            "offline_browser_status": "AWAITING_EVIDENCE",
            "fresh_checkout_status": "AWAITING_EVIDENCE",
            "controls": {"stale_digest_refused": stale_refused,
                         "rehashed_wrong_value_refused": recomputed_refused,
                         "excessive_request_refused": budget_refused},
            "record": checked}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("generate", "verify", "inspect-c08", "inspect-c09"))
    parser.add_argument("path", nargs="?", type=Path)
    args = parser.parse_args(argv)
    if args.action == "generate" and args.path is None:
        result = build_receipt()
    elif args.action == "verify" and args.path is not None:
        with args.path.open("rb") as stream:
            result = verify(stream.read(MAX_BYTES+1))
    elif args.action == "inspect-c08" and args.path is not None:
        result = inspect_c08(args.path)
    elif args.action == "inspect-c09" and args.path is None:
        result = inspect_c09()
    else:
        parser.error("generate / inspect-c09 take no path; verify / inspect-c08 require a path")
    print(canonical(result).decode("ascii"))


if __name__ == "__main__":
    main()
