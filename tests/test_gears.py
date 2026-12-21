import random,unittest
from fibfinity369.gears import *
class Gear(unittest.TestCase):
    def test_dense(self):
        for d in (1,2,3):
            data=tuple(5*i-7 for i in range(1<<d))
            for ax in range(d):
                for sign in (-1,1):
                    self.assertEqual(dense_reference(data,ax,sign),trace(data,[(ax,sign)])["state"])
        with self.assertRaises(ValueError): dense_reference(tuple(range(16)),1)
        with self.assertRaises(ValueError): trace(tuple(range(4096)),[(0,1)]*512)
    def test_word_axis_and_mutants(self):
        data=tuple(range(8))
        n=(4,-1,3)
        self.assertEqual(permute(coordinate(data,n),(2,0,1)),coordinate(permute(data,(2,0,1)),(3,4,-1)))
        self.assertNotEqual(coordinate(data,n),coordinate(data,(-1,4,3)))
        rng=random.Random(636)
        for _ in range(72):
            seq=[(rng.randrange(3),rng.choice([-1,1])) for _ in range(27)]
            a=trace(data,seq)
            self.assertEqual(trace(a["state"],a["inverse"])["state"],data)
            self.assertEqual(coordinate(data,a["displacement"]),a["state"])
            self.assertNotEqual(trace(data,[(0,1),(0,1)])["state"],data)
    def test_polynomial(self):
        v=tuple(range(8))
        for a in range(3):
            t=trace(v,[(a,1)])["state"]
            tt=trace(t,[(a,1)])["state"]
            self.assertEqual(tt,tuple(x+y for x,y in zip(v,t)))
        self.assertEqual(set(report()["experiments"]["B04"]),{"1","2","3","6","9"})
