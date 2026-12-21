import unittest
import json
from decimal import Decimal as D

from fibfinity369.analytic import (
    AnalyticDomainError, evaluate, evaluate_real, recurrence_receipt,
    numeric_receipt, slice_receipts, spectral_modes,
)


class AnalyticTests(unittest.TestCase):
    def test_integers_and_sign_mutations(self):
        expected = [(-10, -55), (-3, 2), (-2, -1), (-1, 1), (0, 0), (1, 1), (11, 89)]
        for branch in (-32, -1, 0, 32):
            for n, exact in expected:
                value = evaluate(n, branch=branch, digits=64)
                self.assertEqual(value.imag, 0)
                self.assertLessEqual(abs(value.real-exact), D("1e-50"))
        self.assertNotEqual(evaluate(-2).real, 1)
        # Wrong positive-root substitution yields (phi-1/phi)/sqrt(5) ~= .447.
        self.assertGreater(evaluate(1).real, D("0.99"))

    def test_half_branches_and_real_extension(self):
        first, second = (evaluate("0.5", branch=k, digits=64) for k in (0,-1))
        self.assertEqual(first.real, second.real)
        self.assertLess(abs(first.imag + second.imag), D("1e-60"))
        self.assertLess(first.imag, D("-0.3"))
        self.assertGreater(second.imag, D("0.3"))
        real = evaluate_real("0.5", digits=64)
        self.assertEqual(real.real, first.real)
        self.assertEqual(real.imag, 0)
        self.assertIsNone(real.branch)
        self.assertIsNone(evaluate(0).phase)
        self.assertEqual(evaluate(0).status, "cancellation")

    def test_residual_precision_and_spectral_signs(self):
        p = recurrence_receipt("-8.2","-3",branch=2,digits=16)
        q = recurrence_receipt("-8.2","-3",branch=2,digits=64)
        self.assertLess(D(p["scaled_error"]), D("1e-12"))
        self.assertLess(D(q["scaled_error"]), D("1e-55"))
        modes = spectral_modes(branch=-1)["modes"]
        self.assertGreater(D(modes[0]["root"]), 1)
        self.assertLess(D(modes[1]["root"]), 0)
        self.assertLess(D(modes[1]["real_log_growth"]), 0)
        self.assertGreater(D(modes[1]["imaginary_log_growth"]), 0)

    def test_extreme_supported_decimal_does_not_float_overflow(self):
        sample = evaluate(200, -200, branch=32)
        self.assertGreater(sample.magnitude.adjusted(), 300)
        self.assertTrue(sample.magnitude.is_finite())
        self.assertIn('"magnitude":', json.dumps(sample.receipt(), allow_nan=False))
        sample = evaluate(200, 200, branch=32)
        self.assertTrue(sample.magnitude.is_finite())

    def test_refusal_and_axis_projections(self):
        for bad in (float("nan"), float("inf"), .125, True, "Infinity", D("NaN"), 203, "1e-101"):
            with self.subTest(value=bad):
                self.assertEqual(numeric_receipt(bad)["status"], "unavailable")
        for kwargs in ({"branch":True}, {"branch":33}, {"digits":81}, {"digits":15}):
            self.assertEqual(numeric_receipt(0, **kwargs)["status"], "unavailable")
        with self.assertRaises(AnalyticDomainError):
            slice_receipts("diagonal", range(2))
        data = [slice_receipts(d, ["-1","0","1"]) for d in ("real","imaginary","diagonal")]
        self.assertEqual([len(row) for row in data], [3,3,3])
        self.assertEqual(len({row[2]["imag"] for row in data}), 3)
