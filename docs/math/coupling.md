# Coupled directional recurrences (R05)

## Shared-state path mode (B06)

State is an integer column vector. Q and R are the two concrete matrices
in the directive. A path executes from left to right, so `("Q", "R")`
applies RQ. From (1,0), it reaches (1,2); the reverse order reaches (1,0).
Both displacements are (1,1). Signed residual is first minus second: (0,2).
This does not define a path-independent field on ordinary coordinates. On
some particular orbits, such as the zero state, the difference disappears.

The additive commutator QR−RQ is ((0,2),(-2,0)). The written product
Q R Q⁻¹ R⁻¹ and chronologically executed loop Q → R → Q⁻¹ → R⁻¹ are
both reported and have determinant one. The latter closes in coordinates
but maps (1,0) to (-3,2), a signed state residual of (-4,2).
To invert an executable word, reverse the order and invert each token.
Certificate obligations are the two exact products, determinant, and
agreement between traced matrix application and recorded state; none are
a proof of physical curvature or a universal claim over model families.

The experiment registry uses identity controls, a commuting Q/Q⁻¹
baseline, and Q/R under the same exact path and word-count budget.
Bounded search enumerates every word of lengths 0 through the selected
depth (at most 5) over four signed moves. It retains the first equal and
unequal same-coordinate state witnesses, when found. Absence means none
found at that depth and from that initial state, not a global theorem.
Direct trace is capped at 256 moves and initial values at 256 bits.

## Forward scalar stencil (B07)

Supply both complete nonnegative axes with identical origin values and
integer weights (a,b,c). The recurrence adds a times the left cell, b
times the lower cell, and c times the diagonal predecessor. With weights
(1,1,1) and unit boundaries it is Delannoy, independently checked against
a binomial sum; diagonal fixtures are 3, 13, 63. Signed and all-zero
weights are allowed, including genuine cancellation; this is not the
standard Fibonacci recurrence.

A local reverse equation over the integers requires a unit diagonal
coefficient c ∈ {−1,1} and all three specified cell values. This
implementation does not extend to negative quadrants: local reversibility
does not establish global existence, compatibility of supplied values, or
uniqueness. Axes each allow indices 0 through 128. Exact arithmetic only;
no physical torque, interference, or spacetime interpretation.

The negative controls reject a singular or determinant-2 inverse, detect
incorrect inverse-word order, detect omission of the Delannoy diagonal,
and reject missing/conflicting boundary data or a nonunit reverse weight.
