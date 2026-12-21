import hashlib,json,subprocess,sys,tempfile,unittest
from pathlib import Path
from fibfinity369.evidence import read,validate
class Foundation(unittest.TestCase):
    def test_manifest(self):
        c=json.loads(Path("docs/mission/manifest.json").read_bytes())
        self.assertEqual(hashlib.sha256(Path("docs/mission/CONTROLLING.md").read_bytes()).hexdigest(),c["directive_sha256"])
        self.assertEqual((len(c["rungs"]),len(c["experiment_register"]),len(c["formal"])),(11,27,10))
        self.assertEqual({x for r in c["rungs"] for x in r["tests"]},set(c["experiment_register"]))
    def test_cli(self):
        for cmd in (["--help"],["--version"],["validate","examples/proposed.json"]):
            self.assertTrue(subprocess.check_output([sys.executable,"-m","fibfinity369",*cmd]))
        self.assertEqual(read(Path("examples/proposed.json"))["status"],"STRUCTURE_ONLY")
    def test_refusals(self):
        sample=json.loads(Path("examples/proposed.json").read_bytes())
        for patch in ({"authority":"dispatch"},{"evidence_class":"FORMALLY_VERIFIED"},{"unknown":1},{"schema":"other"}):
            with self.assertRaises(ValueError): validate({**sample,**patch})
        with tempfile.TemporaryDirectory() as d:
            p=Path(d,"bad.json")
            for raw in (b'{"x":1,"x":2}',b' '*65537,b'['*4000+b']'*4000):
                p.write_bytes(raw)
                with self.assertRaises(ValueError): read(p)
