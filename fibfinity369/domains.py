"""R02 exact second-order recurrences; matrix states are (u[n+1], u[n])."""
from dataclasses import dataclass
from fractions import Fraction
from math import gcd
import re


class NonUnitError(ValueError):
    """A requested full-state inverse does not exist in the chosen ring."""


class CycleBudgetError(ValueError):
    """A small finite-state enumeration did not complete within budget."""


@dataclass(frozen=True)
class Domain:
    kind: str
    modulus: int | None = None

    def __post_init__(self):
        if type(self.kind) is not str or self.kind not in ('Z', 'Q', 'Zm'):
            raise ValueError('unknown domain tag')
        if self.kind == 'Zm':
            if type(self.modulus) is not int or self.modulus < 2:
                raise ValueError('Zm requires integer modulus >= 2')
        elif self.modulus is not None:
            raise ValueError('modulus only permitted for Zm')

    def coerce(self, value):
        if self.kind == 'Q' and type(value) in (int, Fraction):
            return Fraction(value)
        if self.kind != 'Q' and type(value) is int:
            return value if self.kind == 'Z' else value % self.modulus
        raise TypeError(f'unsupported scalar for {self.kind}')

    def encode(self, value):
        """Exact external scalar: decimal strings, rational pair of strings."""
        value = self.coerce(value)
        return [str(value.numerator), str(value.denominator)] if self.kind == 'Q' else str(value)

    def decode(self, value):
        if self.kind == 'Q':
            if type(value) is not list or len(value) != 2:
                raise ValueError('expected a canonical rational pair')
            n, d = (_decimal(x) for x in value)
            if d <= 0 or gcd(n, d) != 1:
                raise ValueError('rational pair must be reduced with positive denominator')
            return Fraction(n, d)
        v = _decimal(value)
        if self.kind == 'Zm' and not 0 <= v < self.modulus:
            raise ValueError('noncanonical residue')
        return v

    def unit(self, value):
        x = self.coerce(value)
        if self.kind == 'Q':
            return x != 0
        if self.kind == 'Z':
            return x in (-1, 1)
        return gcd(x, self.modulus) == 1

    def invert(self, value):
        x = self.coerce(value)
        if not self.unit(x):
            raise NonUnitError(f'coefficient is not a unit in {self.kind}')
        if self.kind == 'Q':
            return 1 / x
        if self.kind == 'Z':
            return x
        return pow(x, -1, self.modulus)


def _decimal(value):
    if type(value) is not str or not re.fullmatch(r'0|-?[1-9][0-9]*', value):
        raise ValueError('expected canonical decimal string')
    return int(value)


Z = Domain('Z')
Q = Domain('Q')

_NAMED = {
    'fibonacci': (1, 1, 0, 1),
    'lucas': (1, 1, 2, 1),
    'pell': (2, 1, 0, 1),
    'jacobsthal': (1, 2, 0, 1),
    'singular': (1, 0, 1, 2),
}


@dataclass(frozen=True)
class Recurrence:
    domain: Domain
    a: int | Fraction
    b: int | Fraction
    u0: int | Fraction
    u1: int | Fraction

    def __post_init__(self):
        if type(self.domain) is not Domain:
            raise TypeError('expected a Domain')
        for attr in ('a', 'b', 'u0', 'u1'):
            object.__setattr__(self, attr, self.domain.coerce(getattr(self, attr)))

    @classmethod
    def named(cls, name, domain=Z):
        if type(name) is not str or name not in _NAMED:
            raise ValueError('unknown recurrence')
        return cls(domain, *_NAMED[name])

    @property
    def matrix(self):
        c = self.domain.coerce
        return ((self.a, self.b), (c(1), c(0)))

    @property
    def determinant(self):
        return self.domain.coerce(-self.b)

    def inverse(self):
        c = self.domain.coerce
        inv = self.domain.invert(self.b)
        return ((c(0), c(1)), (inv, c(-self.a * inv)))

    def power(self, exponent):
        if type(exponent) is not int or abs(exponent) > 4096:
            raise ValueError('matrix exponent must be an integer within +/-4096')
        c = self.domain.coerce
        m = self.inverse() if exponent < 0 else self.matrix
        result = ((c(1), c(0)), (c(0), c(1)))
        k = abs(exponent)
        while k:
            if k & 1:
                result = self._multiply(result, m)
            k >>= 1
            if k:
                m = self._multiply(m, m)
        return result

    def _multiply(self, left, right):
        return tuple(tuple(self.domain.coerce(sum(left[i][k] * right[k][j] for k in range(2)))
                           for j in range(2)) for i in range(2))

    def _state(self, state):
        if type(state) not in (tuple, list) or len(state) != 2:
            raise ValueError('expected ordered state pair')
        return tuple(self.domain.coerce(v) for v in state)

    def step(self, state):
        x, y = self._state(state)
        return self.domain.coerce(self.a * x + self.b * y), x

    def state_at(self, index):
        m = self.power(index)
        return tuple(self.domain.coerce(r[0] * self.u1 + r[1] * self.u0) for r in m)

    def value(self, index):
        return self.state_at(index)[1]

    def embed_in_q(self):
        if self.domain != Z:
            raise ValueError('only the exact Z -> Q embedding is provided')
        return Recurrence(Q, self.a, self.b, self.u0, self.u1)

    def cycle(self, budget, initial=None):
        """Literal toy-state enumeration only, 2 <= modulus <= 16."""
        if self.domain.kind != 'Zm' or self.domain.modulus > 16:
            raise ValueError('cycle enumeration is limited to toy moduli 2 through 16')
        if type(budget) is not int or not 1 <= budget <= 256:
            raise ValueError('cycle budget must be 1 through 256 transitions')
        state = (self.u1, self.u0) if initial is None else self._state(initial)
        seen = {state: 0}
        for i in range(1, budget + 1):
            state = self.step(state)
            if state in seen:
                return {'transient': seen[state], 'period': i - seen[state], 'transitions': i}
            seen[state] = i
        raise CycleBudgetError('cycle not established before the budget was exhausted')


@dataclass(frozen=True)
class FibonacciWord:
    """An ordered finite substitution word, not a sequence of numbers."""
    depth: int

    def __post_init__(self):
        if type(self.depth) is not int or not 0 <= self.depth <= 20:
            raise ValueError('word depth must be 0 through 20')

    def expand(self):
        word = 'A'
        for _ in range(self.depth):
            word = ''.join('AB' if symbol == 'A' else 'A' for symbol in word)
        return word
