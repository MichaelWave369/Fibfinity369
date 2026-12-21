from copy import deepcopy
import unittest
from fibfinity369.interop import bridge,challenge,example,relationships,require
from fibfinity369.evidence import sha
class Bridge(unittest.TestCase):
    def test_interop_and_refusals(self):
        v=example()
        self.assertEqual(require(v)["status"],"LOCAL_FIXTURE_RECOMPUTED")
        for k,val in (("authority","run"),("source_pin","drift"),("schema","future"),("permissions",{"dispatch":True})):
            x=deepcopy(v)
            x["body"][k]=val
            x["sha256"]=sha(x["body"])
            with self.assertRaises(ValueError): require(x)
    def test_mutating_export_does_not_change_policy(self):
        x=example()
        x["body"]["permissions"]["dispatch"]=True
        x["sha256"]=sha(x["body"])
        with self.assertRaisesRegex(ValueError,"PERMISSION"):
            require(x)
        self.assertFalse(example()["body"]["permissions"]["dispatch"])
        self.assertEqual(require(example())["status"],"LOCAL_FIXTURE_RECOMPUTED")

    def test_relations_and_genesis_negatives(self):
        n=relationships()
        self.assertEqual(n["lost_at_2_2"],["1","3"])
        self.assertTrue(n["preserved_at_1_1"])
        q=challenge()
        self.assertFalse(set(q["training"])&set(q["holdout"]))
        self.assertEqual(len(q["cases"]),30)
        self.assertFalse(any(i["training_matches"]=="6" and i["target"]=="jacobsthal" for i in q["cases"]))
