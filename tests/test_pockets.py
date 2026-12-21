from fractions import Fraction as F
from itertools import product
import unittest

from fibfinity369.pockets import (
    Edge, IDENTITY, Pocket, Q, fixture, flatten, fold, observe, partition,
    reconstruct, step, time_pair_rows, unfold,
)


class PocketTests(unittest.TestCase):
    def test_b09_fold_and_independent_array_steps(self):
        for size, depth in ((1, 0), (3, 1), (6, 2), (9, 3)):
            root = fixture(size)
            flat = flatten(root)
            total, residual = fold(root)
            self.assertEqual(len(flat), size)
            self.assertEqual(max(map(len, flat)), depth)
            self.assertEqual(unfold(total, residual), root)
            self.assertEqual(total, sum(flat.values()))
            self.assertEqual(observe([[1] * size], tuple(flat.values())), (total,))
        root = Pocket((), 1, (Pocket((0,), 2), Pocket((1,), 3)))
        collision = Pocket((), 2, (Pocket((0,), 1), Pocket((1,), 3)))
        self.assertEqual(fold(root, keep_residual=False), fold(collision, keep_residual=False))
        with self.assertRaises(ValueError):
            unfold(6, None)
        edges = (Edge((), (0,), 1), Edge((0,), (1,), 1))
        cases = (
            (edges, "sequential", (4, 1, 1)),
            (edges, "synchronous", (4, 4, -2)),
            (edges[::-1], "sequential", (9, -1, -2)),
        )
        for ordered, mode, expected in cases:
            current = step(root, ordered, mode=mode)
            self.assertEqual(tuple(flatten(current).values()), expected)
            self.assertEqual(fold(current)[0], 6)
            if mode == "sequential":
                self.assertEqual(step(current, ordered, mode=mode, reverse=True), root)
        with self.assertRaises(ValueError):
            step(root, edges, mode="synchronous", reverse=True)

    def test_addresses_bounds_and_cycle_refusal(self):
        cyclic = Pocket((), 0)
        object.__setattr__(cyclic, "children", (cyclic,))
        cases = [cyclic, Pocket((), 0, (Pocket((1,), 0),)), Pocket((False,), 0)]
        for depth in (5,):
            chain = Pocket((0,) * depth, 0)
            for i in reversed(range(depth)):
                chain = Pocket((0,) * i, 0, (chain,))
            cases.append(chain)
        for root in cases:
            with self.assertRaises(ValueError):
                flatten(root)
        with self.assertRaises(ValueError):
            unfold(0, (((0,), 1), ((1,), 2), ((0, 0), 3)))

    def test_c01_phi11_pinned_fixture_and_independent_oracle(self):
        rows = time_pair_rows(Q)
        a, b = (2, 3), (9, 3)
        self.assertEqual(observe(rows[:1], a), observe(rows[:1], b))
        self.assertNotEqual(observe(rows, a), observe(rows, b))
        for u, v in product(range(-4, 5), repeat=2):
            readings = observe(rows, (u, v))
            self.assertEqual(readings, (v, u))
            self.assertEqual(reconstruct(rows, readings, width=2)["origin"], (u, v))
        with self.assertRaises(ValueError):
            time_pair_rows(None)
        wrong_rows = time_pair_rows(IDENTITY)
        self.assertEqual(reconstruct(wrong_rows, (3, 2), width=2)["status"], "inconsistent")
        self.assertEqual(reconstruct(wrong_rows, (3, 3), width=2)["status"], "affine")
        # A wrong full-rank model can fit but does not authenticate the operator.
        wrong_full_rank = time_pair_rows(((1, 1), (2, 0)))
        self.assertEqual(reconstruct(wrong_full_rank, (3, 2), width=2)["origin"], (1, 3))

    def test_c02_rank_kernel_and_rational_affine_set(self):
        duplicate = reconstruct(((0, 1), (0, 1)), (3, 3), width=2)
        self.assertEqual((duplicate["rank"], duplicate["nullity"]), (1, 1))
        self.assertEqual(duplicate["kernel"], ((1, 0),))
        self.assertEqual(duplicate["status"], "affine")
        rows = ((2, 4, 6), (0, 1, 1), (2, 5, 7))
        result = reconstruct(rows, (10, F(1, 2), F(21, 2)), width=3)
        self.assertEqual((result["rank"], result["nullity"]), (2, 1))
        self.assertEqual(result["origin"], (4, F(1, 2), 0))
        for t in (-3, 0, F(2, 7)):
            x = tuple(o + t * d for o, d in zip(result["origin"], result["kernel"][0]))
            self.assertEqual((2*x[0]+4*x[1]+6*x[2], x[1]+x[2], 2*x[0]+5*x[1]+7*x[2]),
                             (10, F(1, 2), F(21, 2)))
        self.assertEqual(observe(rows, result["kernel"][0]), (0, 0, 0))

    def test_c03_refinement_and_c04_conditional_congruence(self):
        states = ((2, 3), (9, 3), (1, 4), (2, 4))
        rows = ((0, 1),)
        coarse = partition(states, rows)
        duplicate = partition(states, rows * 2)
        fine = partition(states, time_pair_rows(Q))
        self.assertEqual(coarse, duplicate)
        self.assertEqual([len(g) for g in coarse], [2, 2])
        self.assertEqual([len(g) for g in fine], [1, 1, 1, 1])
        for group in fine:
            self.assertTrue(any(set(group) <= set(c) for c in coarse))
        def leaves(node):
            return (node.value,) if not node.children else tuple(
                x for child in node.children for x in leaves(child))
        def constructor(x, expose_hidden):
            local = x[0] if expose_hidden else x[1]
            return Pocket((), 0, (Pocket((0,), 10, (Pocket((0, 0), local),)),
                                   Pocket((1,), 5)))
        a, b = states[:2]
        self.assertEqual(observe(rows, a), observe(rows, b))
        self.assertEqual(sum(leaves(constructor(a, False))), sum(leaves(constructor(b, False))))
        self.assertNotEqual(sum(leaves(constructor(a, True))), sum(leaves(constructor(b, True))))

    def test_c05_characteristic_polynomial_not_complete(self):
        identity, shear = IDENTITY, ((1, 1), (0, 1))
        invariants = lambda m: (m[0][0] * m[1][1] - m[0][1] * m[1][0],
                                m[0][0] + m[1][1])
        self.assertEqual(invariants(identity), invariants(shear))
        self.assertNotEqual(identity, shear)
        self.assertNotEqual(observe(identity, (0, 1)), observe(shear, (0, 1)))
        # Every similarity of I equals I; equivalently ranks of M-I differ.
        deltas = [tuple(tuple(a-b for a,b in zip(ar,br)) for ar,br in zip(m, IDENTITY))
                  for m in (identity, shear)]
        self.assertEqual([reconstruct(d, (0, 0), width=2)["rank"] for d in deltas], [0, 1])
