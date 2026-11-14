# Semantic Input Adapter v0.1.0 (draft)
AI understands; deterministic code constrains. The host-neutral packet is a manual model handoff, not a model API integration. No paid call, live model, OCR, or automatic skill execution.

## Flow
Source text → extraction packet (instructions, candidate schema, exact text, SHA-256) → authorized human/model produces candidate JSON → strict import (schema, source digest, exact substring evidence, row containment, normalizer) → review bundle. Model output is untrusted. Caller controls research request; model cannot set permissions. All semantic candidates require human confirmation; no approval endpoint yet. Do not bypass review using standalone router. Preserve original externally; packet and evidence contain private data, never commit them or send to a model without authorization.

## Boundaries
Literal matching cannot verify who said something, current demand, negation, language interpretation, complete extraction or matching row meaning. Product schema currently brand/model/quantity; technical requirements not representable as typed fields stay in raw inquiry. Multiple sources and conflict merging are not implemented. Dates only literal ISO; relative dates and ranges remain unknown. Missing data is permitted; no fabricated values. Source IDs and options are program-generated. JSON duplicate keys rejected. Files must be new; stdout status-only. This is not an independent semantic evaluation.

## Validation plan
Offline fixtures: multilingual text, multiple rows, exact quotation, hallucinated values, digest mismatch, invalid quantity, extra permission, no automatic execution. Future controlled model tests compare rule adapter and semantic candidate completeness, field exactness, row association and review burden on independent synthetic/redacted cases; critical false acceptance zero. No results claimed yet.

[Scene implementation](../inputs/customer-due-diligence/README.md).
