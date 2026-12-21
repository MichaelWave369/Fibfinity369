# R06 · Exact pocket and observation laboratory

This is a finite rational model, not physical gear mechanics or holography.
A pocket has one signed rational value and an ordered tuple of children. Its
address is the tuple of zero-based child slots from root `()`. Validation
admits at most nine nodes and depth three, rejects shared nodes/tree cycles
and noncanonical addresses, and does not reinterpret mesh couplings as tree
edges. The fixtures contain 1, 3, 6, and 9 nodes at depths 0–3.

## Fold and mesh update

Canonical preorder is the array layout. Folding returns the sum of all node
values and, unless explicitly omitted, every non-root address and value. The
root is recovered by subtracting the residual values from the sum. Thus the
residual plus sum preserves the tree and exact state without any compression
claim. The sum observation agrees with applying the all-ones row to the flat
array. Lossy fold drops the residual; it maps both (1,2,3) and (2,1,3) to 6.

A directed mesh edge couples two declared addresses by the exact linear map
`(a,b) ↦ (a+k(a+b), b-k(a+b))`. Its pair sum is invariant; replacing k
with −k inverts it. Ordered sequential execution inverts by reversing edge
order and negating k. Synchronous execution evaluates all additive transfers
against one snapshot. It conserves the global sum, but no inverse is offered.
The three-node fixture has two adjacent edges, making an actual mesh over
the ordered tree: forward sequential gives (4,1,1), reversed edge order
gives (9,−1,−2), and synchronous gives (4,4,−2), all totaling 6.

## Observations and preserved negative outcomes

Gaussian reduction over rational values returns a particular solution and
basis of the common kernel for consistent systems. This denotes the whole
affine solution set when not unique; inconsistent systems have no origin.
Finite sample classes are separate from the full rational affine space.
Duplicated sensors do not improve rank; adding a view cannot merge existing
classes. In the recursive fixture, a constructor using only observed
coordinates respects the declared equivalence. Changing it to expose a hidden
coordinate breaks congruence. Boundary minimality beyond these examples is
open. Trace and determinant (and the identical characteristic polynomial for
the two 2×2 fixtures) do not imply similarity: the ranks of I−I and shear−I
are 0 and 1.

## Read-only ΦInfinitum comparison

Reviewed [Φ11 proof notes](https://github.com/MichaelWave369/PhiInfinitum/blob/86b8844136c84a321ddad206a66f8fbc944fc5eb/docs/research/phi11-bidirectional-geometry.md)
and [Node BigInt tests](https://github.com/MichaelWave369/PhiInfinitum/blob/86b8844136c84a321ddad206a66f8fbc944fc5eb/test/bidirectional-geometry.test.js)
at commit `86b8844136c84a321ddad206a66f8fbc944fc5eb`. The Python witness independently evaluates the
array observations for every signed pair in [−4,4]² and reproduces the
specified collision: (2,3) and (9,3) read 3 initially, and their known-Q
pairs read (3,2) and (3,9). The tests reject an unknown operator and expose
inconsistent or ambiguous readings under I. A wrong full-rank operator can
instead return a different, exactly fitted state; readings alone do not
authenticate the operator. This is read-only fixture compatibility, not
integration with ΦInfinitum or a replacement for its exact replay.

Run `python -m unittest discover -s tests -p test_pockets.py -v`.
Receipts are in `experiments/r06.json`. Evidence is bounded exact computation;
no theorem-prover or physical verification is claimed.
