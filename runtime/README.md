# ZHUL Runtime reference v0.1
Python standard library, deterministic intent-to-plan compiler. No API, execution, installation, secret access or tool calls. Run from repository root:
```sh
python3 runtime/planner.py --intent diagnose-and-redesign --allow-draft
python3 -m unittest discover -s runtime/tests -v
```
Default blocks unverified skills. --allow-draft is only for sandbox evaluation. direct emits no skill. Output includes status, ordered steps, exact version and SHA-256, stop policy; no model invocation. Caller must actually implement envelope validation, host loading, step state, privacy and authorization checks before production use. Schema v1 registry and dependency-free Core skills only. See docs/skill-runtime-protocol.md and docs/skill-composition-protocol.md.
