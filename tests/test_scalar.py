import random, unittest
from fibfinity369.scalar import *
class Exact(unittest.TestCase):
    def test_methods_and_mutants(self):
        for n in (*range(-100,101),-4096,-369,0,636,963,4096):
            self.assertEqual(state(n),iterative(n))
            self.assertEqual(state(n),apply(power(n),(1,0)))
            self.assertEqual(fib(n),state(n)[1])
        self.assertNotEqual(fib(-6),abs(fib(-6))) # wrong unsigned negative mutation
        self.assertNotEqual(state(6),state(7)) # off by one has a real counterexample
        self.assertEqual(values(-1,1),((-1,1),(0,0),(1,1)))
    def test_misc_signed(self):
        rng=random.Random(369)
        for _ in range(369):
            m,n=(rng.randrange(-90,90) for _ in range(2))
            self.assertEqual(mul(power(m),power(n)),power(m+n))
            self.assertEqual(determinant(power(n)),(-1 if n%2 else 1))
            self.assertEqual(fib(n+1)*fib(n-1)-fib(n)**2,(-1 if n%2 else 1))
            self.assertEqual(fib(m+n),fib(m)*fib(n+1)+fib(m-1)*fib(n))
            seed=(rng.randrange(-120,120),rng.randrange(-120,120))
            self.assertEqual(move(move(seed,n),-n),seed)
    def test_bounds(self):
        for v in (True,4097,-4097,"1"):
            with self.assertRaises(ValueError): fib(v)
        with self.assertRaises(ValueError): trace((1,0),513)
        with self.assertRaises(ValueError): move((1<<256,0),-2)
        self.assertEqual(trace((1,0),-2),((1,0),(0,1),(1,-1)))
    def test_report(self):
        self.assertEqual(report()["experiments"]["A04"]["cassini_cases"],201)
