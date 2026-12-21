# Fibfinity369 · Operation Infinite Recurrence

An offline mathematical instrument for exact signed recurrences, independent tensor axes, shared-state path order, observable and hidden structure, and explicitly approximate analytic extensions.

## Run locally

From a clean checkout with Python 3.11+ and Node 22.22.1:

```sh
npm --prefix site ci --ignore-scripts --no-audit --no-fund
npm --prefix site run build
python -m fibfinity369.observatory
```

Open `http://127.0.0.1:8773/`. A candidate ZIP already includes built assets and needs only Python. Standard Windows terminal: run the same Python command from the extracted directory. Stop with Ctrl+C. No cloud account, registry publication, or installed service. The application does not control actual hardware or execute external jobs.

```sh
python -m fibfinity369 fib -6
python -m fibfinity369.experiment_suite generate > experiments-receipt.json
python -m fibfinity369.experiment_suite verify experiments-receipt.json
python -m unittest discover -s tests -v
bash scripts/run-formal.sh  # pinned Lean and Mathlib already available
```

[Observatory guide](docs/research/observatory.md) · [Proof scope](docs/research/proofs.md) · [Interoperability boundaries](docs/interop/candidate.md) · [Mission ledger](docs/mission/STATUS.md) · [Controlling directive](docs/mission/CONTROLLING.md). Rungs establish engineering evidence, not public or scientific release. Archive integrity is not signer identity.
