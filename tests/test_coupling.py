"""B06–B07 controls for exact coupled models."""
import json
import math
import unittest

from fibfinity369.coupling import (
    I, bounded_search, commutators, determinant, experiment_registry,
    forward_stencil, inverse_matrix, inverse_word, local_reverse_cell, trace_path,
)


class CoupledPathTests(unittest.TestCase):
    def test_b06_exact_order_and_residuals(self):
        first = trace_path(("Q", "R"))
        second = trace_path(("R", "Q"))
        self.assertEqual(first["coordinate"], (1, 1))
        self.assertEqual(first["coordinate"], second["coordinate"])
        self.assertEqual(first["matrix"], ((1, 0), (2, 1)))
        self.assertEqual(second["matrix"], ((1, 2), (0, 1)))
        self.assertEqual(first["state"], (1, 2))
        self.assertEqual(second["state"], (1, 0))
        self.assertEqual(first["history"][1]["state"], (1, 1))
        c = commutators()
        self.assertEqual(c["additive_qr_minus_rq"], ((0, 2), (-2, 0)))
        self.assertEqual(c["group_q_r_qi_ri_written_order"], ((-3, 2), (-2, 1)))
        self.assertEqual(c["loop_q_r_qi_ri_execution_order"], ((-3, -2), (2, 1)))
        self.assertEqual(determinant(c["group_q_r_qi_ri_written_order"]), 1)
        self.assertEqual(determinant(c["loop_q_r_qi_ri_execution_order"]), 1)
        witnesses = experiment_registry()
        self.assertEqual(witnesses["noncommuting_alternative"]["loop_signed_residual"], (-4, 2))
        for name in ("no_coupling", "commuting_baseline"):
            self.assertEqual(witnesses[name]["path_signed_residual"], (0, 0))
            self.assertEqual(witnesses[name]["loop"]["matrix"], I)
            self.assertEqual(witnesses[name]["loop_signed_residual"], (0, 0))
            self.assertIsNone(witnesses[name]["search"]["unequal_endpoint"])
        self.assertEqual({x["search"]["word_count"] for x in witnesses.values()}, {85})
        self.assertEqual(json.dumps(witnesses), json.dumps(experiment_registry()))

    def test_b06_inverse_and_wrong_inverse_control(self):
        word = ("Q", "R", "R")
        self.assertEqual(inverse_word(word), ("R-", "R-", "Q-"))
        self.assertEqual(trace_path(word + inverse_word(word), (2, 3))["state"], (2, 3))
        wrong_inverse = tuple(reversed(inverse_word(word)))
        self.assertNotEqual(trace_path(word + wrong_inverse, (2, 3))["state"], (2, 3))
        with self.assertRaises(ValueError):
            inverse_matrix(((1, 2), (2, 4)))
        with self.assertRaises(ValueError):
            inverse_matrix(((2, 0), (0, 1)))

    def test_b06_search_bounds_and_orbit_exception(self):
        search = bounded_search(2)
        self.assertEqual(search["word_count"], 21)
        self.assertIsNotNone(search["equal_endpoint"])
        self.assertIsNotNone(search["unequal_endpoint"])
        self.assertIsNone(bounded_search(2, (0, 0))["unequal_endpoint"])
        self.assertIsNone(bounded_search(0)["equal_endpoint"])
        with self.assertRaises(ValueError):
            bounded_search(6)
        with self.assertRaises(ValueError):
            trace_path(("bad",))
        with self.assertRaises(ValueError):
            trace_path(("Q",) * 257)


class ForwardStencilTests(unittest.TestCase):
    def test_b07_delannoy_against_independent_binomial_sum(self):
        grid = forward_stencil(9, 9, weights=(1, 1, 1), x_axis=[1]*10, y_axis=[1]*10)
        self.assertEqual(tuple(grid[n][n] for n in (1, 2, 3)), (3, 13, 63))
        for x, y in ((x, y) for x in range(10) for y in range(10)):
            expected = sum(math.comb(x, k)*math.comb(y, k)*2**k for k in range(min(x, y)+1))
            self.assertEqual(grid[x][y], expected)
        wrong = forward_stencil(1, 1, weights=(1, 1, 0), x_axis=(1, 1), y_axis=(1, 1))
        self.assertNotEqual(wrong[1][1], 3)

    def test_b07_signed_cancellation_and_zero_weights(self):
        grid = forward_stencil(2, 2, weights=(1, 1, -2), x_axis=[1]*3, y_axis=[1]*3)
        self.assertEqual(grid, ((1, 1, 1), (1, 0, -1), (1, -1, -2)))
        grid = forward_stencil(2, 2, weights=(0, 0, 0), x_axis=(3, 5, 7), y_axis=(3, 11, 13))
        self.assertEqual(grid, ((3, 11, 13), (5, 0, 0), (7, 0, 0)))

    def test_b07_explicit_boundaries_and_local_reverse_negative_controls(self):
        with self.assertRaises(TypeError):
            forward_stencil(1, 1, weights=(1, 1, 1))
        with self.assertRaises(ValueError):
            forward_stencil(1, 1, weights=(1, 1, 1), x_axis=(0, 1), y_axis=(1, 1))
        with self.assertRaises(ValueError):
            forward_stencil(-1, 1, weights=(1, 1, 1), x_axis=(), y_axis=(1, 1))
        for c in (0, 2, -2):
            with self.assertRaises(ValueError):
                local_reverse_cell(current=0, left=1, below=1, weights=(1, 1, c))
        self.assertEqual(local_reverse_cell(current=7, left=4, below=5, weights=(1, 1, -1)), 2)
        with self.assertRaises(TypeError):
            local_reverse_cell(current=7, left=4, weights=(1, 1, -1))
