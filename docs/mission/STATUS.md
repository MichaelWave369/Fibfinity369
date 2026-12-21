# Infinite Recurrence status

Target MIT-only main began at 2d465e5027e32da077b795a991fcec236f898f74. No open PRs, rulesets, protected main, or hosted run observed before work. CI is a procedural gate. The directive SHA-256 is 322510b52110a290e7861dbd7a5af7a7b60ba90a9761df0ae67aa1eb0fd33f01. R00 establishes offline entry and baseline validation. Each rung requires exact-head branch and PR verification and a healthy preceding main. R08 additionally requires independently verified Lean proofs at their full stated scope. Source merges are not release authority.

R00 initial local gate: Python passed; whitespace audit detected existing hard breaks in the verbatim directive. Narrow Git attribute retains the exact owner-supplied bytes while preserving standard whitespace checks on all implementation files.

- R00 [PR #1](https://github.com/MichaelWave369/Fibfinity369/pull/1), candidate `45fb85b8d978e5a91d9c6bbe3692d0f42276f5fd`, merged `82d9ff385dfcaf480d60952ab3ba511da3e942fa`, 3 local Python tests, [exact-head Linux/Windows PR CI](https://github.com/MichaelWave369/Fibfinity369/actions/runs/50704170666). Scope/data preflight only; no proof promoted.

- R01 [PR #2](https://github.com/MichaelWave369/Fibfinity369/pull/2), candidate `adf50ef6259363112c1d5971e66347e4c671f209`, merged `1da558483382f75dd3e91fa25d81b6f418781f1a`, 7 local Python tests, [exact-head Linux/Windows PR CI](https://github.com/MichaelWave369/Fibfinity369/actions/runs/50704294440). A01–A05: 206 signed three-path cases, 201 Cassini and 1,681 signed addition checks.

- R02 [PR #3](https://github.com/MichaelWave369/Fibfinity369/pull/3), candidate `a9f2a2f3f7941b50fce0e1bf6d5667a3b7a7dec1`, merged `2dc8d74e31bbfc03c0d10287bf2635560380caba`, 13 local Python tests, [exact-head Linux/Windows PR CI](https://github.com/MichaelWave369/Fibfinity369/actions/runs/50704388342). A06–A09: independent exhaustive small finite oracle (moduli 2–5), honest singular transient and nonunit refusals.

- R03 [PR #4](https://github.com/MichaelWave369/Fibfinity369/pull/4), candidate `a9966f8d7a512c752ddc40ab6c598fa9d97a869e`, merged `254bee98bc726ce86f43562e817c2b5899d5c24b`, 16 local Python tests, [exact-head Linux/Windows PR CI](https://github.com/MichaelWave369/Fibfinity369/actions/runs/50704484118). B01–B03 and B08: independent signed line oracle, separability and diagonal counterexample.

- R04 [PR #5](https://github.com/MichaelWave369/Fibfinity369/pull/5), candidate `7c149ccc74a514cb67166d95ae7678822b0407d8`, merged `24a379bcdfb9f8a04430fd4639ce461eddfe76be`, 19 local Python tests, [exact-head Linux/Windows PR CI](https://github.com/MichaelWave369/Fibfinity369/actions/runs/50704587470). B04–B05: nine-axis factored runs and dense oracle for dimensions at most three.

- R05 [PR #6](https://github.com/MichaelWave369/Fibfinity369/pull/6), candidate `c13ef98c58e304a5307cb5d2067bc5260428438d`, merged `3d663ac9ecd49f1032e52441f56b00b8a9ba23e8`, 25 local Python tests, [exact-head Linux/Windows PR CI](https://github.com/MichaelWave369/Fibfinity369/actions/runs/50704709400). R05 first candidate test correctly exposed an erroneous handwritten expected commutator; only the expected matrix and docs were corrected after independent recomputation.

- R06 [PR #7](https://github.com/MichaelWave369/Fibfinity369/pull/7), candidate `7bc2dddaf18641dd4628c9f620dc6d717fef5f28`, merged `457f8ca8e9b37dffb063eb1703d99fff1bd37f74`, 6 local Python tests, [exact-head Linux/Windows PR CI](https://github.com/MichaelWave369/Fibfinity369/actions/runs/50704814463). R06 additionally reproduced 81 Φ11 signed observations against the pinned input.
