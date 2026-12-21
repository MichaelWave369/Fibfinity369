import unittest
from fractions import Fraction
from itertools import product

from fibfinity369.domains import (
    CycleBudgetError, Domain, FibonacciWord, NonUnitError, Q, Recurrence, Z,
)


class DomainTests(unittest.TestCase):
    def test_A06_named_and_singular(self):
        expected = {
            'fibonacci': [0, 1, 1, 2, 3, 5],
            'lucas': [2, 1, 3, 4, 7, 11],
            'pell': [0, 1, 2, 5, 12, 29],
            'jacobsthal': [0, 1, 1, 3, 5, 11],
            'singular': [1, 2, 2, 2, 2, 2],
        }
        for name, terms in expected.items():
            self.assertEqual([Recurrence.named(name).value(i) for i in range(6)], terms)
        for domain in (Z, Q, Domain('Zm', 4)):
            r = Recurrence.named('singular', domain)
            self.assertNotEqual((2, 0), (2, 1))
            self.assertEqual(r.step((2, 0)), r.step((2, 1)))
            with self.assertRaises(NonUnitError):
                r.power(-1)

    def test_A06_inverse_and_determinant(self):
        for domain, b in ((Z, -1), (Z, 1), (Q, Fraction(2, 3)), (Domain('Zm', 8), 3)):
            r = Recurrence(domain, 3, b, 2, 4)
            inverse = r.inverse()
            matrix = r.matrix
            product_ = [[domain.coerce(sum(matrix[i][k] * inverse[k][j] for k in range(2)))
                         for j in range(2)] for i in range(2)]
            self.assertEqual(product_, [[1, 0], [0, 1]])
            self.assertEqual(r.determinant, domain.coerce(-b))
            self.assertEqual(r.step(r.state_at(-1)), r.state_at(0))
        for domain in (Z, Domain('Zm', 8)):
            with self.assertRaises(NonUnitError):
                Recurrence(domain, 1, 2, 0, 1).value(-1)

    def test_A07_exhaustive_oracle(self):
        for m in range(2, 6):
            ring = Domain('Zm', m)
            states = list(product(range(m), repeat=2))
            for a, b in states:
                r = Recurrence(ring, a, b, 0, 0)
                table = {(x, y): ((a*x + b*y) % m, x) for x, y in states}
                permutation = len(set(table.values())) == len(states)
                self.assertEqual(permutation, ring.unit(b))
                for initial in states:
                    chain = [initial]
                    for _ in states:
                        chain.append(table[chain[-1]])
                    i, j = next((i, j) for j in range(1, len(chain))
                                for i in range(j) if chain[i] == chain[j])
                    self.assertEqual(r.cycle(m*m, initial),
                                     {'transient': i, 'period': j-i, 'transitions': j})
                    if permutation:
                        self.assertEqual(i, 0)
        r = Recurrence(Domain('Zm', 4), 1, 0, 1, 2)
        self.assertEqual(r.cycle(16), {'transient': 1, 'period': 1, 'transitions': 2})
        with self.assertRaises(CycleBudgetError):
            r.cycle(1)

    def test_A08_exact_embedding_and_serialization(self):
        r = Recurrence.named('jacobsthal')
        q = r.embed_in_q()
        self.assertEqual([q.value(i) for i in range(30)], [Fraction(r.value(i)) for i in range(30)])
        with self.assertRaises(NonUnitError):
            r.value(-1)
        self.assertEqual(q.value(-1), Fraction(1, 2))
        for x in (Fraction(0), Fraction(-7, 5), Fraction(2**130, 3)):
            self.assertEqual(Q.decode(Q.encode(x)), x)
        mod = Domain('Zm', 7)
        self.assertEqual(mod.encode(-1), '6')
        self.assertEqual(mod.decode('6'), 6)
        for malformed in (['2', '2'], ['1', '-2'], ['3', '0'], ['01', '2'], '1/2'):
            with self.assertRaises(ValueError):
                Q.decode(malformed)
        with self.assertRaises(ValueError):
            mod.decode('-1')

    def test_A09_finite_word(self):
        f = Recurrence.named('fibonacci')
        for depth in range(13):
            word = FibonacciWord(depth).expand()
            self.assertEqual((len(word), word.count('A'), word.count('B')),
                             (f.value(depth+2), f.value(depth+1), f.value(depth)))
        self.assertEqual(FibonacciWord(4).expand(), 'ABAABABA')
        self.assertNotEqual(FibonacciWord(4).expand(), ''.join(sorted(FibonacciWord(4).expand())))

    def test_invalid_inputs(self):
        for modulus in (False, 1, 2.0):
            with self.assertRaises(ValueError):
                Domain('Zm', modulus)
        for x in (True, 1.0, '1', None):
            with self.assertRaises(TypeError):
                Recurrence(Z, x, 1, 0, 1)
        for x in (False, 4097, -4097, 2.0):
            with self.assertRaises(ValueError):
                Recurrence.named('fibonacci').power(x)
        for x in (True, -1, 21):
            with self.assertRaises(ValueError):
                FibonacciWord(x)
        with self.assertRaises(ValueError):
            Recurrence.named('fibonacci', Domain('Zm', 17)).cycle(256)
