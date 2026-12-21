# R10 offline reproducer candidate

From a source checkout, run:

```sh
python -m fibfinity369.experiment_suite generate > receipt.json
python -m fibfinity369.experiment_suite verify receipt.json
python -m unittest discover -s tests
```

The report contains all 27 planned IDs. It re-runs bounded checked instances
and C06 numerical samples with explicit seed blocks, budgets and evidence
classes. C08 still needs a source-bound PhiLemma replay and actual theorem
checker positive/negative receipts; C09 still needs fresh-checkout provenance
and independent offline browser import. These are explicit incomplete rows,
not passes or silently dropped fixtures.

Replay refuses stale or tampered digests, rehashed altered content, expanded
budgets, duplicate keys, and oversized payloads. Exact integers use decimal
strings, and exact rationals use reduced numerator/denominator strings. The
receipt digest is only an integrity checksum, not proof of provenance,
identity, authority or release readiness. The suite runs no imported commands,
makes no network calls and grants no authority or dispatch. Ecosystem labels
describe local fixture/read-only boundaries, not verified live interoperability.

Independent prior proof-receipt custody inspection is available as
`python -m fibfinity369.experiment_suite inspect-c08 evidence`. This
rechecks byte pins and does not rerun a theorem prover. When the R09
observatory backend is present, `python -m fibfinity369.experiment_suite
inspect-c09` exercises the backend replay; this does not prove browser
import or independent fresh checkout. These separately scoped witness
commands do not alter canonical bytes of the portable main suite.

C08 now loads only the four byte-pinned prior checker receipts, verifying their custody without re-executing proof search. C09 now recomputes the actual Observatory backend, including overflow, stale digest and recomputed-digest false-value controls. Browser replay and fresh candidate proof are reported separately rather than manufactured by the CLI.
