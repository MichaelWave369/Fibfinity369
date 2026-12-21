"""Emit deterministic JSON evidence for bounded experiments A06–A09."""
import json

from fibfinity369.domains import Domain, FibonacciWord, NonUnitError, Q, Recurrence, Z


def receipt():
    a06 = {}
    for name in ('fibonacci', 'lucas', 'pell', 'jacobsthal', 'singular'):
        a06[name] = [Z.encode(Recurrence.named(name).value(i)) for i in range(6)]
    status = {}
    for label, ring in [('Z', Z), ('Q', Q), ('Z/4Z', Domain('Zm', 4)), ('Z/5Z', Domain('Zm', 5))]:
        row = {}
        for name in ('fibonacci', 'jacobsthal', 'singular'):
            r = Recurrence.named(name, ring)
            try:
                row[name] = {'inverse': [[ring.encode(v) for v in x] for x in r.inverse()]}
            except NonUnitError:
                row[name] = {'refused': 'nonunit'}
        status[label] = row
    z = Recurrence.named('jacobsthal')
    q = z.embed_in_q()
    singular = Recurrence.named('singular')
    f = Recurrence.named('fibonacci')
    return {
        'schema': 'fibfinity369.r02.experiments.v1',
        'class': 'bounded_exact_computation_not_formal_verification',
        'A06': {'first_six_terms': a06, 'inverse_matrix': status,
                'collision': {'inputs': [['2', '0'], ['2', '1']],
                              'images': [[Z.encode(v) for v in singular.step(s)] for s in ((2, 0), (2, 1))]}},
        'A07': {'modulus': 4, 'transition_budget': 16,
                'permutation_fibonacci': Recurrence.named('fibonacci', Domain('Zm', 4)).cycle(16),
                'transient_singular': Recurrence.named('singular', Domain('Zm', 4)).cycle(16)},
        'A08': {'forward_first_30_equal': all(z.value(i) == q.value(i) for i in range(30)),
                'rational_predecessor': Q.encode(q.value(-1)),
                'integer_full_state_inverse': status['Z']['jacobsthal']},
        'A09': [{'depth': k, 'word': w, 'counts': [w.count('A'), w.count('B')],
                 'length': len(w), 'expected_length': f.value(k + 2)}
                for k in range(9) for w in [FibonacciWord(k).expand()]],
    }


if __name__ == '__main__':
    print(json.dumps(receipt(), sort_keys=True, separators=(',', ':'), allow_nan=False))
