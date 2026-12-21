"""R05: exact shared-state paths and a distinct forward integer stencil."""
from itertools import product

I = ((1, 0), (0, 1))
Q = ((1, 1), (1, 0))
R = ((0, 1), (1, 1))
SYMBOLS = ("Q", "R", "Q-", "R-")
OPPOSITE = dict(zip(SYMBOLS, SYMBOLS[2:] + SYMBOLS[:2]))
STEP = dict(zip(SYMBOLS, ((1, 0), (0, 1), (-1, 0), (0, -1))))
MAX_WORD = 256
MAX_SEARCH_DEPTH = 5
MAX_GRID_SIDE = 128
MAX_INPUT_BITS = 256


def _integer(value):
    if type(value) is not int or value.bit_length() > MAX_INPUT_BITS:
        raise ValueError("expected a bounded integer")
    return value


def _vector(sequence, size):
    if not isinstance(sequence, (list, tuple)) or len(sequence) != size:
        raise ValueError(f"expected exactly {size} integers")
    return tuple(_integer(value) for value in sequence)


def _matrix(value):
    if not isinstance(value, (list, tuple)) or len(value) != 2:
        raise ValueError("expected a 2-by-2 integer matrix")
    return tuple(_vector(row, 2) for row in value)


def _word(value):
    if not isinstance(value, (list, tuple)) or len(value) > MAX_WORD:
        raise ValueError(f"expected a sequence of at most {MAX_WORD} moves")
    if any(type(symbol) is not str or symbol not in OPPOSITE for symbol in value):
        raise ValueError("unknown path move")
    return tuple(value)


def determinant(matrix):
    (a, b), (c, d) = matrix
    return a*d - b*c


def _mul(a, b):
    return tuple(tuple(sum(a[i][k]*b[k][j] for k in range(2)) for j in range(2))
                 for i in range(2))


def _apply(matrix, vector):
    return tuple(sum(a*b for a, b in zip(row, vector)) for row in matrix)


def inverse_matrix(matrix):
    """Invert over the integers; reject zero and other nonunit determinants."""
    matrix = _matrix(matrix)
    (a, b), (c, d) = matrix
    det = determinant(matrix)
    if det not in (-1, 1):
        raise ValueError("only determinant +1 or -1 has an integer inverse")
    return ((det*d, -det*b), (-det*c, det*a))


def inverse_word(word):
    return tuple(OPPOSITE[token] for token in reversed(_word(word)))


def trace_path(word, initial=(1, 0), *, q=Q, r=R):
    """Execute left-to-right on a column state, hence A then B composes B A."""
    word = _word(word)
    q, r = _matrix(q), _matrix(r)
    ops = dict(zip(SYMBOLS, (q, r, inverse_matrix(q), inverse_matrix(r))))
    state = _vector(initial, 2)
    coord = (0, 0)
    total = I
    history = [{"move": None, "coordinate": coord, "state": state}]
    for move in word:
        op = ops[move]
        x, y = STEP[move]
        coord = (coord[0] + x, coord[1] + y)
        state = _apply(op, state)
        total = _mul(op, total)
        history.append({"move": move, "coordinate": coord, "state": state})
    return {
        "word": word, "initial": history[0]["state"], "coordinate": coord,
        "state": state, "matrix": total, "history": history,
    }


def commutators(q=Q, r=R):
    """Distinguish written algebraic order from chronological path order."""
    q, r = _matrix(q), _matrix(r)
    qi, ri = inverse_matrix(q), inverse_matrix(r)
    qr, rq = _mul(q, r), _mul(r, q)
    return {
        "additive_qr_minus_rq": tuple(tuple(x-y for x, y in zip(a, b))
                                      for a, b in zip(qr, rq)),
        "group_q_r_qi_ri_written_order": _mul(_mul(qr, qi), ri),
        "loop_q_r_qi_ri_execution_order": _mul(_mul(_mul(ri, qi), r), q),
    }


def _difference(left, right):
    return tuple(x-y for x, y in zip(left, right))


def bounded_search(max_depth=3, initial=(1, 0), *, q=Q, r=R):
    """Search same-coordinate endpoints for both relationships, through a hard cap."""
    if type(max_depth) is not int or not 0 <= max_depth <= MAX_SEARCH_DEPTH:
        raise ValueError(f"max_depth must be an integer in [0, {MAX_SEARCH_DEPTH}]")
    initial = _vector(initial, 2)
    q, r = _matrix(q), _matrix(r)
    inverse_matrix(q)
    inverse_matrix(r)
    buckets = {}
    equal, unequal = None, None
    visited = 0
    for length in range(max_depth + 1):
        for word in product(SYMBOLS, repeat=length):
            result = trace_path(word, initial, q=q, r=r)
            visited += 1
            coord, state = result["coordinate"], result["state"]
            states = buckets.setdefault(coord, {})
            if equal is None and state in states:
                equal = _witness(states[state], word, coord, state, state)
            if unequal is None and states and state not in states:
                other_state, other_word = next(iter(states.items()))
                unequal = _witness(other_word, word, coord, other_state, state)
            states.setdefault(state, word)
    return {"max_depth": max_depth, "word_count": visited,
            "equal_endpoint": equal, "unequal_endpoint": unequal}


def _witness(first, second, coord, left, right):
    return {"first": first, "second": second, "coordinate": coord,
            "first_state": left, "second_state": right,
            "signed_residual_first_minus_second": _difference(left, right)}


def forward_stencil(x_size, y_size, *, weights, x_axis, y_axis):
    """Compute H[x][y]; x_axis[i] is H[i][0], y_axis[j] is H[0][j]."""
    for size in (x_size, y_size):
        if type(size) is not int or not 0 <= size <= MAX_GRID_SIDE:
            raise ValueError(f"axis maxima must lie in [0, {MAX_GRID_SIDE}]")
    a, b, c = _vector(weights, 3)
    x_axis, y_axis = _vector(x_axis, x_size + 1), _vector(y_axis, y_size + 1)
    if x_axis[0] != y_axis[0]:
        raise ValueError("explicit boundaries conflict at the origin")
    grid = [list(y_axis)]
    for x in range(1, x_size + 1):
        grid.append([x_axis[x]])
        for y in range(1, y_size + 1):
            grid[x].append(a*grid[x-1][y] + b*grid[x][y-1] + c*grid[x-1][y-1])
    return tuple(map(tuple, grid))


def local_reverse_cell(*, current, left, below, weights):
    """Solve one diagonal predecessor, not a global negative-quadrant extension."""
    a, b, c = _vector(weights, 3)
    if c not in (-1, 1):
        raise ValueError("reverse requires a unit diagonal weight in Z")
    return c*(_integer(current) - a*_integer(left) - b*_integer(below))


def experiment_registry(initial=(1, 0), max_depth=3):
    """Compare path modes with exactly identical words, seeds and search budgets."""
    initial = _vector(initial, 2)
    results = {}
    for name, q, r in (("no_coupling", I, I), ("commuting_baseline", Q, inverse_matrix(Q)),
                       ("noncommuting_alternative", Q, R)):
        first = trace_path(("Q", "R"), initial, q=q, r=r)
        second = trace_path(("R", "Q"), initial, q=q, r=r)
        loop = trace_path(("Q", "R", "Q-", "R-"), initial, q=q, r=r)
        round_trip = trace_path(first["word"] + inverse_word(first["word"]), initial, q=q, r=r)
        results[name] = {
            "equal_displacement": first["coordinate"] == second["coordinate"],
            "first": first, "second": second, "loop": loop, "inverse_round_trip": round_trip,
            "path_signed_residual": _difference(first["state"], second["state"]),
            "loop_signed_residual": _difference(loop["state"], initial),
            "inverse_signed_residual": _difference(round_trip["state"], initial),
            "commutators": commutators(q, r),
            "search": bounded_search(max_depth, initial, q=q, r=r),
        }
    return results
