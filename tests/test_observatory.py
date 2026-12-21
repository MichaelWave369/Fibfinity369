import unittest
from pathlib import Path
from fibfinity369.observatory import run,replay
from fibfinity369.evidence import sha
PARAMS={
 "line":{"index":"-6"},
 "foundry":{"a":"1","b":"2","seed0":"0","seed1":"1","index":"-1","domain":"Z","modulus":"4"},
 "plane":{"family":"index-sum","radius":"3","seeds":"0,1,1,2"},
 "tensor":{"dimension":"9","coordinates":"2,1,-1,0,0,0,0,0,0"},
 "paths":{"mode":"shared","first":"Q R","second":"R Q"},
 "coupling":{"a":"1","b":"1","c":"1","radius":"3","boundary":"1"},
 "pockets":{"size":"3","mode":"sequential","observer":"single"},
 "complex":{"real":"0.5","imag":"0","branch":"0","digits":"34"},
 "vault":{}}
class Observable(unittest.TestCase):
    def test_real_computation_in_all_nine(self):
        x={s:run(s,d)["body"]["output"] for s,d in PARAMS.items()}
        self.assertEqual(x["line"]["value"],"-8")
        self.assertIn("Nonunit",x["foundry"]["inverse_status"])
        self.assertIn(["2","2","3"],x["plane"]["cells"])
        self.assertEqual(x["tensor"]["basis_entries"],"512")
        self.assertTrue(x["paths"]["same_endpoint"])
        self.assertFalse(x["paths"]["same_state"])
        self.assertEqual(x["coupling"]["corner"],"63")
        self.assertEqual(x["pockets"]["reconstruction"]["status"],"affine")
        self.assertNotEqual(x["complex"]["half_branch_comparison"][0]["imag"],x["complex"]["half_branch_comparison"][1]["imag"])
        self.assertEqual(len(x["vault"]["audit"]["dependencies"]),32)
    def test_replay_and_mutation(self):
        x=run("line",PARAMS["line"])
        self.assertEqual(replay(x),x)
        x["body"]["output"]["value"]="8"
        with self.assertRaisesRegex(ValueError,"digest"): replay(x)
        x["sha256"]=sha(x["body"])
        with self.assertRaisesRegex(ValueError,"differs"): replay(x)
        with self.assertRaises(ValueError): run("line",{"index":"4097"})
        with self.assertRaises(ValueError): run("tensor",{**PARAMS["tensor"],"dimension":"10"})
        with self.assertRaises(ValueError): run("line",{"index":"3","authority":"dispatch"})
    def test_positive_inverse_and_paired(self):
        x=run("foundry",{**PARAMS["foundry"],"domain":"Q","seed0":"1/2"})["body"]["output"]
        self.assertIsNotNone(x["inverse"])
        z=run("pockets",{**PARAMS["pockets"],"observer":"paired"})["body"]["output"]
        self.assertFalse(z["collision_of_distinct_states"])
        self.assertEqual(z["reconstruction"]["status"],"unique")
