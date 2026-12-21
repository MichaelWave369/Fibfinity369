from itertools import product
import unittest
from fibfinity369.lattice import Field,seed_rank_2d,report
def line(a,b,n):
    if n>=0:
        for _ in range(n): a,b=b,a+b
    else:
        for _ in range(-n): a,b=b-a,a
    return a
def oracle(seed, point):
    if not point: return seed[0]
    k=len(seed)//2
    return line(oracle(seed[:k],point[1:]),oracle(seed[k:],point[1:]),point[0])
class Lattice(unittest.TestCase):
    def test_oracles(self):
        for d in (2,3):
            seeds=tuple(range(2**d))
            for family in ("product","index-sum","seed-cube"):
                f=Field(family,d,seeds if family=="seed-cube" else ())
                cube=f.cube()
                for pos in product(range(-2,3),repeat=d):
                    ans=f.sample(pos)
                    self.assertEqual(ans,oracle(cube,pos))
                    for i in range(d):
                        a=list(pos);b=list(pos);a[i]+=1;b[i]+=2
                        self.assertEqual(ans+f.sample(a),f.sample(b))
                if family=="seed-cube": self.assertEqual(cube,seeds)
    def test_shapes_and_rank(self):
        f=Field("seed-cube",2,(0,1,1,2))
        self.assertEqual(seed_rank_2d(f),2)
        self.assertEqual(seed_rank_2d(Field("product",2)),1)
        self.assertEqual(seed_rank_2d(Field("seed-cube",2,(0,0,0,0))),0)
        g=Field("seed-cube",3,(11,9,7,6,4,5,8,10))
        self.assertEqual(g.permute([2,0,1]).sample((3,-1,2)),g.sample((-1,2,3)))
        self.assertEqual(g.slice([2,1],(-1,0,0),(2,3),(3,4))[0],(2,2))
        with self.assertRaises(ValueError): Field("product",9).slice(range(9),[0]*9,[-6]*9,[6]*9)
        with self.assertRaises(ValueError): Field("product",9).slice(list(range(9)),[0]*9,[-6]*9,[6]*9)
    def test_diagonal_counterexample(self):
        f=Field("index-sum",2)
        y=[f.sample((n,n)) for n in range(-8,9)]
        self.assertNotEqual(y[10],y[8]+y[9])
        self.assertTrue(all(c==3*b-a for a,b,c in zip(y,y[1:],y[2:])))
        self.assertEqual(report()["experiments"]["B02"]["diagonal_at_2_2"],"3")
