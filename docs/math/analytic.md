# R07: Branch-indexed Fibonacci interpolation

Let φ = (1 + √5)/2 and ψ = −φ⁻¹. For an integer k define

    L+ = log φ, L−(k) = −log φ + i (2k+1)π
    f_k(z) = [exp(z L+) − exp(z L−(k))] / √5.

This is an entire function **once k is fixed**. The exponential of either
logarithm is a root λ of λ²−λ−1 = 0. Multiplying this relation by
exp(z L) proves that each exponential satisfies the two-step identity,
and linearity gives f_k(z+2) = f_k(z+1) + f_k(z). At every integer n,
exp(i(2k+1)πn) = (−1)ⁿ. The two initial values are 0 and 1, and
the recurrence is reversible, so all branches agree with signed Fibonacci.
This mathematical derivation is separate from the sampled check and is not
a machine-checked analytic proof.

At z = 1/2 the negative-root term has opposite imaginary signs for k = 0
and k = −1. Their gap is 2 φ⁻¹ᐟ² / √5, about 0.703155. Integer observables
therefore do not identify a unique entire extension. For real x the
alternative is [φˣ − φ⁻ˣ cos(πx)] / √5; cosine changes sign under a unit
shift and the same real recurrence follows. It is the real projection of
the k = 0 extension on the real axis, not a claim of uniqueness.

The companion eigenmodes multiply by φ and ψ per unit real step; moduli
φ and φ⁻¹ account for forward growth and decay, reversed backward.
On the imaginary axis, mode 1 has no amplitude growth; the logarithmic
slope of mode 2 is −(2k+1)π. This axis is a mathematical parameter,
not a physical dimension, time direction or extrapolation warrant.

## Reproduction and limits

Run `python -m unittest discover -s tests -p test_analytic.py` for the
dependency-free checks. With a separately available mpmath 1.3.0, run
`python -m experiments.c06` for the independent 115-digit reference.
The engine uses Decimal exponentials and range-reduced Decimal Taylor
trigonometry; the comparison uses mpmath's independent arithmetic and,
for integer anchors, an independent exact stepping loop. The receipt is
deterministic for the checked Python/mpmath implementation; compare
numerically with the frozen bounds on a new runtime. Tests do not install
dependencies; if mpmath is unavailable, the independent sweep is not run.

At 16, 34, 64 and 80 output digits, independently report integer errors,
absolute error near zero, relative error at large magnitude, recurrence
residual, real-extension error, magnitude, and phase discrepancy weighted by
min(1, magnitude) because phase can be ill-conditioned near zero. The
phase output itself is an estimate, not an independent guarantee of
significant digits. Cancellation ratio is output magnitude divided by summed
unsubtracted term magnitudes; ratios below 1e-4 are flagged and phase at
computed zero is null. A zero sampled residual is not a proof. Near-zero
phase may be very inaccurate even if scaled/absolute error is small.
A finite output below binary64 limits is Decimal text, not a rounded float.

Public coordinates must be bounded decimal text, Decimal or int, |x|,|y|
at most 202; nonzero magnitudes below 1e-100 are refused. No floats,
nonfinite values, arbitrary exponents or unbounded precision. Branch |k| at
most 32, 16–80 significant digits, and up to 129 points per slice. A
residual also needs x+1 and x+2 in-domain. Arithmetic/domain failures in
point receipts are explicit null numeric values, never clipped estimates.
Limits are software constraints, not assertions about mathematical existence.
