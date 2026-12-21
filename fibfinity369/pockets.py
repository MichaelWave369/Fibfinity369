"""Bounded exact rational pocket and observation models."""
from dataclasses import dataclass
from fractions import Fraction

MAX_DEPTH = 3
MAX_NODES = 9
Q = ((1, 1), (1, 0))
IDENTITY = ((1, 0), (0, 1))


def _q(value):
    if type(value) not in (int, Fraction):
        raise ValueError("expected an exact rational")
    return Fraction(value)


@dataclass(frozen=True)
class Pocket:
    address: tuple
    value: int | Fraction
    children: tuple = ()


@dataclass(frozen=True)
class Edge:
    source: tuple
    destination: tuple
    weight: int | Fraction


def flatten(root):
    """Canonical preorder; address is the sequence of zero-based child slots."""
    out = {}
    seen = set()

    def visit(node, address):
        if len(address) > MAX_DEPTH or len(out) >= MAX_NODES:
            raise ValueError("pocket bound exceeded")
        if type(node) is not Pocket or id(node) in seen:
            raise ValueError("invalid node, shared child, or cycle")
        if (type(node.address) is not tuple
                or any(type(part) is not int or part < 0 for part in node.address)
                or node.address != address or type(node.children) is not tuple):
            raise ValueError("invalid address or child order")
        seen.add(id(node))
        out[address] = _q(node.value)
        for i, child in enumerate(node.children):
            visit(child, address + (i,))

    visit(root, ())
    return out


def fold(root, *, keep_residual=True):
    flat = flatten(root)
    total = sum(flat.values(), Fraction(0))
    return total, tuple(list(flat.items())[1:]) if keep_residual else None


def unfold(total, residual):
    if type(residual) is not tuple or len(residual) >= MAX_NODES:
        raise ValueError("missing or malformed residual")
    groups = {(): []}
    values = {}
    for address, value in residual:
        if (type(address) is not tuple or not 1 <= len(address) <= MAX_DEPTH
                or any(type(p) is not int or p < 0 for p in address)
                or address in groups or address[:-1] not in groups):
            raise ValueError("invalid residual address")
        siblings = groups[address[:-1]]
        if address[-1] != len(siblings):
            raise ValueError("missing or reordered sibling")
        siblings.append(address)
        groups[address] = []
        values[address] = _q(value)
    values[()] = _q(total) - sum(values.values(), Fraction(0))

    def rebuild(address):
        return Pocket(address, values[address], tuple(map(rebuild, groups[address])))

    root = rebuild(())
    if fold(root)[1] != residual:
        raise ValueError("noncanonical residual order")
    return root


def step(root, edges, *, mode, reverse=False):
    """Directed shear transfers on signed quantities; total is invariant.

    Sequential steps use each prior update; reverse uses reverse edge order and
    the negative weight. Synchronous steps read one immutable snapshot; no
    inverse is advertised for that mode.
    """
    flat = flatten(root)
    if type(edges) is not tuple or len(edges) > 18:
        raise ValueError("expected bounded ordered tuple of edges")
    if mode not in ("sequential", "synchronous") or (reverse and mode != "sequential"):
        raise ValueError("unknown update mode or unavailable inverse")
    for edge in edges:
        if type(edge) is not Edge:
            raise ValueError("invalid edge")
        for key in (edge.source, edge.destination):
            if type(key) is not tuple or any(type(i) is not int for i in key) or key not in flat:
                raise ValueError("unknown boundary address")
        if edge.source == edge.destination:
            raise ValueError("self coupling is not allowed")
        _q(edge.weight)

    # Local operator on a,b is (a + k(a+b), b - k(a+b)); pair total
    # is unchanged, making the negative weight its exact inverse.
    old = flat.copy()
    for edge in reversed(edges) if reverse else edges:
        read = flat if mode == "sequential" else old
        k = _q(edge.weight) * (-1 if reverse else 1)
        delta = k * (read[edge.source] + read[edge.destination])
        flat[edge.source] += delta
        flat[edge.destination] -= delta
    return unfold(sum(flat.values(), Fraction(0)), tuple(list(flat.items())[1:]))


def _matrix(rows, width):
    if type(width) is not int or not 1 <= width <= MAX_NODES or len(rows) > 32:
        raise ValueError("matrix bounds exceeded")
    if any(len(row) != width for row in rows):
        raise ValueError("invalid matrix shape")
    return tuple(tuple(_q(x) for x in row) for row in rows)


def observe(rows, state):
    x = tuple(_q(v) for v in state)
    return tuple(sum((a * b for a, b in zip(row, x)), Fraction(0))
                 for row in _matrix(rows, len(x)))


def reconstruct(rows, readings, *, width):
    """Return exact rank, kernel basis, and an affine solution description."""
    a = _matrix(rows, width)
    if len(a) != len(readings):
        raise ValueError("reading count mismatch")
    work = [list(row) + [_q(y)] for row, y in zip(a, readings)]
    pivots = []
    for col in range(width):
        pivot = next((i for i in range(len(pivots), len(work)) if work[i][col]), None)
        if pivot is None:
            continue
        row = len(pivots)
        work[row], work[pivot] = work[pivot], work[row]
        d = work[row][col]
        work[row] = [v / d for v in work[row]]
        for i in range(len(work)):
            if i != row:
                c = work[i][col]
                work[i] = [v - c * p for v, p in zip(work[i], work[row])]
        pivots.append(col)
    free = [i for i in range(width) if i not in pivots]
    kernel = []
    for col in free:
        vector = [Fraction(0)] * width
        vector[col] = Fraction(1)
        for row, p in enumerate(pivots):
            vector[p] = -work[row][col]
        kernel.append(tuple(vector))
    feasible = all(any(row[:width]) or not row[-1] for row in work)
    origin = [Fraction(0)] * width if feasible else None
    if origin is not None:
        for row, p in enumerate(pivots):
            origin[p] = work[row][-1]
    status = "inconsistent" if not feasible else ("affine" if free else "unique")
    return {"status": status, "rank": len(pivots), "nullity": len(free),
            "kernel": tuple(kernel), "origin": None if origin is None else tuple(origin)}


def time_pair_rows(operator):
    """Select second coordinate now and after a *declared* 2x2 operator."""
    if operator is None or len(operator) != 2:
        raise ValueError("one declared 2x2 operator required")
    return ((0, 1), _matrix(operator, 2)[1])


def partition(states, rows):
    """Stable first-appearance equivalence classes on at most 144 states."""
    if len(states) > 144:
        raise ValueError("finite state bound exceeded")
    groups = {}
    for state in states:
        x = tuple(_q(v) for v in state)
        groups.setdefault(observe(rows, x), []).append(x)
    return tuple(tuple(group) for group in groups.values())


def fixture(size):
    """Canonical 1/3/6/9-node examples, reaching depths 0/1/2/3."""
    if type(size) is not int or size not in (1, 3, 6, 9):
        raise ValueError("unknown fixture size")
    addresses = ((), (0,), (1,), (0, 0), (0, 1), (1, 0),
                 (0, 0, 0), (0, 0, 1), (1, 0, 0))[:size]
    values = {a: Fraction(i + 1, i % 3 + 1) for i, a in enumerate(addresses)}

    def build(address):
        return Pocket(address, values[address], tuple(
            build(a) for a in addresses if a and a[:-1] == address))

    return build(())
