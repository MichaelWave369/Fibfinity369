"""Independent C06 numerical gate. Run python -m experiments.c06."""
import json

from fibfinity369.analytic import (
    evaluate, evaluate_real, recurrence_receipt, numeric_receipt,
    slice_receipts, spectral_modes,
)

# Inputs frozen separately from evaluation. No random draws, network, or timers.
PROTOCOL = {
    "id": "C06.v1", "digits": (16, 34, 64, 80), "oracle_digits": 115,
    "integers": (-100, -21, -10, -3, -2, -1, 0, 1, 2, 11, 100),
    "branches": (-2, -1, 0, 1, 2),
    "points": (("0.5", "0"), ("-1.5", "0.25"), ("0", "0.75"), ("-8", "-3"),
               ("16.25", "2.5"), ("0.00000000000000000000000000000001", "0")),
    "criterion": "absolute near zero, relative above unit magnitude, phase conditioned by magnitude; tolerance 10^-(digits-7)",
}


def integer_oracle(n):
    # Direct integer stepping, not Binet and not the production integer engine.
    a, b = 0, 1
    for _ in range(abs(n)):
        a, b = b, a+b
    return -a if n < 0 and n % 2 == 0 else a


def _reference(mp, xs, ys, k, *, positive_root=False):
    x = mp.mpc(xs, ys)
    phi = (1 + mp.sqrt(5)) / 2
    log_b = mp.log(phi - 1) if positive_root else mp.log(phi-1) + (2*k+1)*mp.pi*1j
    return (mp.power(phi,x) - mp.exp(log_b*x))/mp.sqrt(5)


def _scaled_error(mp, actual, expected):
    return abs(actual-expected) / max(mp.mpf(1), abs(expected))


def run(mp):
    rows = []
    with mp.workdps(PROTOCOL["oracle_digits"]):
        for digits in PROTOCOL["digits"]:
            bound = mp.power(10, -(digits-7))
            errors = {"integer": [], "near_zero_absolute": [], "complex": [], "recurrence": [],
                      "real_variant": [], "magnitude": [], "phase_conditioned": []}
            for n in PROTOCOL["integers"]:
                for branch in PROTOCOL["branches"]:
                    value = evaluate(n, branch=branch, digits=digits)
                    actual = mp.mpc(str(value.real), str(value.imag))
                    errors["integer"].append(_scaled_error(mp, actual, integer_oracle(n)))
            for xs, ys in PROTOCOL["points"]:
                for branch in PROTOCOL["branches"]:
                    expected = _reference(mp, xs, ys, branch)
                    value = evaluate(xs, ys, branch=branch, digits=digits)
                    actual = mp.mpc(str(value.real), str(value.imag))
                    errors["complex"].append(_scaled_error(mp, actual, expected))
                    errors["magnitude"].append(_scaled_error(mp, mp.mpf(str(value.magnitude)), abs(expected)))
                    if abs(expected) > bound:
                        diff = abs(mp.mpf(str(value.phase))-mp.arg(expected))
                        errors["phase_conditioned"].append(min(diff, abs(2*mp.pi-diff)) * min(mp.mpf(1), abs(expected)))
                    if abs(expected) <= mp.mpf("1e-12"):
                        errors["near_zero_absolute"].append(abs(actual-expected))
                    residual = recurrence_receipt(xs, ys, branch=branch, digits=digits)
                    errors["recurrence"].append(mp.mpf(residual["scaled_error"]))
            for xs in ("0.5", "-1.5", "-8", "16.25", "0"):
                observed = mp.mpf(str(evaluate_real(xs, digits=digits).real))
                errors["real_variant"].append(_scaled_error(mp, observed, mp.re(_reference(mp,xs,"0",0))))
            maxima = {key:max(values, default=mp.mpf(0)) for key, values in errors.items()}
            failed = [k for k,e in maxima.items() if e > bound]
            if failed:
                raise AssertionError(f"C06 numerical criteria: {failed}; maxima={maxima}")
            rows.append({"digits":digits, "tolerance":mp.nstr(bound, 8),
                         "comparisons":{key:len(values) for key,values in errors.items()},
                         "maxima":{key:mp.nstr(e, 10) for key,e in maxima.items()}})

        half_delta = abs(_reference(mp,"0.5","0",0)-_reference(mp,"0.5","0",-1))
        flawed = _reference(mp,"1","0",0,positive_root=True)
        mutation_refused = abs(flawed-1) > mp.mpf("0.1")
        sign_mutation_refused = abs(integer_oracle(-2)-abs(integer_oracle(-2))) == 2
        if not half_delta > mp.mpf("0.6") or not (mutation_refused and sign_mutation_refused):
            raise AssertionError("C06 control failed")
        if numeric_receipt("NaN")["status"] != "unavailable":
            raise AssertionError("C06 nonfinite input not refused")

        return {
            "protocol": PROTOCOL, "oracle_version": mp.__version__,
            "evidence_class": "sampled_numeric_only", "precision_sweep": rows,
            "half_index_branch_delta": mp.nstr(half_delta, 25),
            "mutations_refused": ["positive_root_substitution", "unsigned_negative_index"],
            "negative_fixture": numeric_receipt("NaN"),
            "slices": {direction:slice_receipts(direction, ("-2","-0.5","0","0.5","2"))
                       for direction in ("real","imaginary","diagonal")},
            "spectrum": spectral_modes(),
        }


if __name__ == "__main__":
    try:
        import mpmath
    except ImportError as exc:
        raise SystemExit("C06 requires separately available mpmath==1.3.0; gate not run") from exc
    if mpmath.__version__ != "1.3.0":
        raise SystemExit("C06 requires mpmath==1.3.0; gate not run")
    print(json.dumps(run(mpmath), sort_keys=True, indent=2, allow_nan=False))
