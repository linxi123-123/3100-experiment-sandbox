# R18.Real-0 Rollback Chain

- Baseline commit contains intentionally buggy source and failing tests.
- Each future repair should create a local commit candidate.
- Rollback is local-only: reset to the previous local commit or remove the experiment directory.
- No remote rollback is required because remote operations are forbidden.
