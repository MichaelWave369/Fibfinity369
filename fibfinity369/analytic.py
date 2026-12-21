"""Bounded Decimal evaluation of the branch-indexed Fibonacci interpolation."""
from dataclasses import dataclass
from decimal import Context, Decimal as D, DecimalException, localcontext
import re

_PI = D("3.141592653589793238462643383279502884197169399375105820974944592307816406286208998628034825342117067982148086513282306647")
MIN_DIGITS, MAX_DIGITS, MAX_BRANCH, MAX_COORD = 16, 80, 32, 202
_NUM = re.compile(r"[+-]?(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+)(?:[eE][+-]?[0-9]{1,3})?\Z")


class AnalyticDomainError(ValueError):
    """Refusal before evaluation; never silently clip or coerce."""


@dataclass(frozen=True)
class Sample:
    real: D
    imag: D
    magnitude: D
    phase: D | None
    branch: int | None
    digits: int
    status: str
    cancellation_ratio: D

    def receipt(self):
        return {key: str(value) if isinstance(value, D) else value
                for key, value in vars(self).items()}


def _coord(value):
    if type(value) is int:
        if abs(value) > MAX_COORD:
            raise AnalyticDomainError("coordinate outside bounded domain")
        return D(value)
    if type(value) is D:
        if not value.is_finite() or len(value.as_tuple().digits) > 120:
            raise AnalyticDomainError("nonfinite coordinate or excessive input precision")
        result = value
    elif type(value) is str and len(value) <= 126 and _NUM.fullmatch(value):
        result = D(value)
    else:
        raise AnalyticDomainError("coordinates require bounded decimal text, Decimal or int")
    if not -MAX_COORD <= result <= MAX_COORD or (result and result.adjusted() < -100):
        raise AnalyticDomainError("coordinate outside bounded domain")
    return result


def _digits(digits):
    if type(digits) is not int or not MIN_DIGITS <= digits <= MAX_DIGITS:
        raise AnalyticDomainError("unsupported precision")


def _branch(branch):
    if type(branch) is not int or abs(branch) > MAX_BRANCH:
        raise AnalyticDomainError("branch index out of range")


def _sincos(x, work):
    # Decimal remainder reduction followed by the two alternating Taylor sums.
    tau = 2 * _PI
    x %= tau
    if x > _PI:
        x -= tau
    elif x < -_PI:
        x += tau
    sq = -(x * x)
    sin_term, cos_term = x, D(1)
    sin_total, cos_total = sin_term, cos_term
    epsilon = D(1).scaleb(-work)
    for i in range(1, 512):
        sin_term *= sq / ((2*i)*(2*i+1))
        cos_term *= sq / ((2*i-1)*(2*i))
        sin_total += sin_term
        cos_total += cos_term
        if max(abs(sin_term), abs(cos_term)) <= epsilon:
            return sin_total, cos_total
    raise ArithmeticError("trigonometric iteration limit")


def _atan(x, work):
    # Half-angle reduction reduces |x| from <=1 to <.42; alternating series.
    reduced = x / (1 + (1+x*x).sqrt())
    sq = -(reduced * reduced)
    term = total = reduced
    epsilon = D(1).scaleb(-work)
    for i in range(1, 512):
        term *= sq
        addition = term / (2*i+1)
        total += addition
        if abs(addition) <= epsilon:
            return 2 * total
    raise ArithmeticError("phase iteration limit")


def _phase(x, y, work):
    if not (x or y):
        return None
    if not x:
        return (_PI / 2).copy_sign(y)
    if abs(y) <= abs(x):
        a = _atan(y / x, work)
        return a if x > 0 else a + (_PI if y >= 0 else -_PI)
    return (_PI / 2).copy_sign(y) - _atan(x / y, work)


def _result(real, imag, branch, digits, work, term_scale):
    mag = (real*real + imag*imag).sqrt()
    phase = _phase(real, imag, work)
    ratio = mag / term_scale if term_scale else D(0)
    status = "cancellation" if ratio < D("1e-4") else "ok"
    with localcontext(Context(prec=digits, Emin=-99999, Emax=99999)):
        return Sample(+real, +imag, +mag, +phase if phase is not None else None,
                      branch, digits, status, +ratio)


def evaluate(real, imag=0, *, branch=0, digits=34):
    """Evaluate f_k on bounded decimal coordinates. Phase is unavailable at zero."""
    x, y = _coord(real), _coord(imag)
    _branch(branch)
    _digits(digits)
    work = digits + 18
    try:
        with localcontext(Context(prec=work, Emin=-99999, Emax=99999)):
            s5 = D(5).sqrt()
            log_phi = ((1+s5)/2).ln()
            theta = (2*branch+1) * _PI
            a = (x*log_phi).exp()
            b = (-x*log_phi-y*theta).exp()
            if not y and x == x.to_integral_value():
                # Enforce the exact negative-root phase for integer arguments;
                # the magnitude is still evaluated independently of exact F(n).
                rb, ib = (-b if int(x) % 2 else b), D(0)
                ra, ia = a, D(0)
            else:
                sa, ca = _sincos(y*log_phi, work)
                sb, cb = _sincos(x*theta-y*log_phi, work)
                ra, ia, rb, ib = a*ca, a*sa, b*cb, b*sb
            return _result((ra-rb)/s5, (ia-ib)/s5, branch, digits, work, (a+b)/s5)
    except DecimalException as exc:
        raise ArithmeticError("decimal numeric failure") from exc


def evaluate_real(real, *, digits=34):
    """Real-valued cos(pi*x) interpolation, not a unique continuation."""
    _digits(digits)
    x = _coord(real)
    work = digits + 18
    with localcontext(Context(prec=work, Emin=-99999, Emax=99999)):
        s5 = D(5).sqrt()
        log_phi = ((1+s5)/2).ln()
        a, b = (x*log_phi).exp(), (-x*log_phi).exp()
        if x == x.to_integral_value():
            cosine = D(-1 if int(x) % 2 else 1)
        else:
            _, cosine = _sincos(_PI*x, work)
        return _result((a-b*cosine)/s5, D(0), None, digits, work, (a+b)/s5)


def numeric_receipt(real, imag=0, *, branch=0, digits=34):
    """Represent domain/numeric refusal without NaN or fabricated values."""
    try:
        return evaluate(real, imag, branch=branch, digits=digits).receipt()
    except (AnalyticDomainError, ArithmeticError) as exc:
        return {"real": None, "imag": None, "magnitude": None, "phase": None,
                "status": "unavailable", "reason": str(exc)}


def recurrence_receipt(real, imag=0, *, branch=0, digits=34):
    """Residual with absolute and relative-to-term-scale diagnostics, not proof."""
    x, y = _coord(real), _coord(imag)
    _digits(digits)
    with localcontext(Context(prec=128, Emin=-99999, Emax=99999)):
        a, b, c = (evaluate(x+i, y, branch=branch, digits=digits)
                   for i in range(3))
        dr, di = c.real-b.real-a.real, c.imag-b.imag-a.imag
        error = (dr*dr+di*di).sqrt()
        scale = max(D(1), a.magnitude+b.magnitude+c.magnitude)
        return {"absolute_error": str(error), "scaled_error": str(error/scale),
                "scale": str(scale), "digits": digits, "branch": branch}


def slice_receipts(direction, coordinates, *, branch=0, digits=34):
    """Evaluate up to 129 ordered samples along a specified axis/diagonal."""
    if type(coordinates) not in (tuple, list) or len(coordinates) > 129:
        raise AnalyticDomainError("invalid or excessive slice")
    if direction not in ("real", "imaginary", "diagonal"):
        raise AnalyticDomainError("unknown slice direction")
    _branch(branch)
    _digits(digits)
    return [{"coordinate": str(_coord(t)), "direction": direction,
             **numeric_receipt(0 if direction == "imaginary" else t,
                               0 if direction == "real" else t,
                               branch=branch, digits=digits)}
            for t in coordinates]


def spectral_modes(*, branch=0, digits=34):
    """Companion-matrix roots, real-step magnitudes and complex-axis log growth."""
    _branch(branch)
    _digits(digits)
    with localcontext(Context(prec=digits, Emin=-99999, Emax=99999)):
        p = (1+D(5).sqrt())/2
        return {"branch": branch, "digits": digits, "modes": [
            {"root": str(p), "real_step_magnitude": str(p),
             "real_log_growth": str(p.ln()), "imaginary_log_growth": "0"},
            {"root": str(-1/p), "real_step_magnitude": str(1/p),
             "real_log_growth": str(-p.ln()), "imaginary_log_growth": str(-(2*branch+1)*_PI)},
        ]}
