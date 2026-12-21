# R02 · Exact generalized recurrence

State is ordered as `(u[n+1], u[n])`; its transition matrix is
`[[a,b],[1,0]]` for the recurrence `u[n+2] = a*u[n+1] + b*u[n]`.
Determinant is `-b`. For a unit `b`, the inverse matrix is
`[[0,1],[1/b,-a/b]]` with operations in the selected ring.
A pair of distinct states `(2,0),(2,1)` collides when `a=1,b=0`.

`Domain("Z")` accepts only plain integers; `Domain("Q")` also accepts
Python's exact Fraction; `Domain("Zm", m)` accepts and normalizes
plain integers with `m >= 2`. Decoder wire values are canonical decimal strings
for integers and residues, or `["numerator","denominator"]` for Q with
positive denominator and coprime components. Floats and booleans are refused.
Equality within each ring uses its canonical representative. There is no
implicit equality or conversion between independently chosen rings.
Negative powers require a full-domain inverse, even if particular states
happen to have integral predecessors. Integer embedding in Q is explicit.
The exact power API has a ±4096 exponent guard; it is not a runtime or memory
claim for arbitrary input scalar sizes. Toy cycle enumeration is limited to
moduli 2 through 16 and 1–256 transitions, with a distinct incomplete refusal.
No claims about large moduli or period formulas.

`FibonacciWord(k)` forms finite ordered words by A→AB, B→A from A
(depth 0), not a numeric sequence. A/B counts and total length follow the
numeric recurrence; sorted words can preserve counts while changing order.

Examples from the repository root:

    python -m unittest discover -s tests -p test_domains.py -v
    python -m fibfinity369.domain_receipts

A06 checks named sequences, domain decisions and an exact collision. A07
tests a permutation and a transient, with an exhaustive independent oracle
over all coefficients and states for moduli 2–5. A08 checks an explicit
embedding and the rational Jacobsthal predecessor 1/2. A09 checks counts,
length and order. These are bounded exact experiments, not formal proof.
PhiLemma compatibility is unqualified: no grammar-verified artifact supplied.
Formal ring-unit equivalence and induction remain separate obligations.
