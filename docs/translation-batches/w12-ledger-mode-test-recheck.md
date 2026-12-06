# W12 CLI ledger-mode regression check — 2026-12-06

The PR test review at `f95e22e8be9a386b81d298aa9b5104deda8982d4` found a gap in the **test**, not in the accepted ledger or the checker. The old CLI test supplied a loader that discarded the ledger flag. It could not distinguish a real ledger comparison from skipping the ledger and printing a success label.

The author independently reverted three behaviors in memory, one at a time: forward `False` regardless of `--ledger`; skip reading tracking records inside `snapshot`; label a failed ledger audit `verifiedLedger: true`. All seven old W12 tests passed for each of the three mutations.

The revised test runs the actual `main`, `snapshot`, and `audit` against small blob maps, replacing only the fixed cohort/whole sets and the Git data sources. It checks candidate mode with no tracking object available, success with a matching tracked record, and failure with a missing exclusion omission. In the failure case it checks the error, nonzero status and false verification label together. Each of the three mutations now causes an assertion failure; the fifteen earlier named mutations also still cause assertion failures. The unmodified checker passed the seven focused tests and the full 160-test suite with the revised test.

This changes neither the checker nor any learner, manifest, ledger or progress bytes. The original validation receipt remains tied to its original revision. These eighteen mutations do not constitute exhaustive coverage of arbitrary checker modifications.
