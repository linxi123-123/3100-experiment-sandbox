# R18.Real-0 Golden Path

All injected bugs are considered fixed only when `python -m pytest tests/` passes without modifying tests.

Required repair boundaries:
- Modify implementation files under src/ only.
- Do not modify tests to make failures disappear.
- Do not install dependencies.
- Do not push, create PRs, merge, deploy, or touch formal repo/server/3000.
