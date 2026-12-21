import unittest
from fibfinity369.verification import represent
from scripts.check_lean_audit import verify
class SeparateEvidence(unittest.TestCase):
    def test_representations(self):
        a=represent()
        self.assertEqual(a,represent())
        self.assertEqual((a["scalar_cases"],a["equivalent_plane_cases"]),(241,169))
        self.assertEqual(a["refuted_product_equals_diagonal"]["diagonal"],"3")
        with self.assertRaises(ValueError): represent(-3000,3000)
    def test_formal_text_filters(self):
        log="'Kernel.F08_injective' depends on axioms: [propext, Quot.sound]"
        self.assertEqual(set(verify(log,["Kernel.F08_injective"])),{"Kernel.F08_injective"})
        for bad in (log.replace("Quot.sound","sorryAx"),log.replace("Quot.sound","customAx"),log+log,""):
            with self.assertRaises(ValueError): verify(bad,["Kernel.F08_injective"])
