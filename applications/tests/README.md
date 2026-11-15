# Application tests
Offline registry and exact alias resolution, unknown-name rejection, Draft gate, workflow forwarding and actual local start using synthetic text. No natural-language classifier, model call, or real business validation.

Invocation tests: discovery, explicit syntax, non-trigger, draft/confirmation gates, input/candidate/plan changes, no side effects during planning, existing directory and actual local start. Run via existing applications CI suite.

[test_knowledge_assistant_preview.py](test_knowledge_assistant_preview.py) — K04.4 stateless planner/selected skill pin and manual scaffold checks; not a natural-language/model or host test.
