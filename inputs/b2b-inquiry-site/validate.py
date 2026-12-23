"""Offline check and drafting plan for a B2B inquiry site fact sheet. Standard library only.

Structure first, then meaning. A fact sheet that passes is well formed, not verified: nothing
here checks whether a statement is true. The plan is advice for whoever runs the skill; it
executes nothing.
"""
import datetime
import json
import re
import sys
from pathlib import Path

CONTRACT_ID = "b2b-inquiry-site-input"
VERSION = "0.1.0"
STATUSES = ("confirmed", "provided", "extracted", "conflict", "unknown")
SOURCE_KINDS = ("user-statement", "document", "third-party")
CERT_STATES = ("valid", "expired", "pending", "claimed", "never-held")
CONSENT = ("written", "none", "confidential", "unknown")
OWNERS = ("own", "third-party", "unknown")
METHODS = ("form", "mailto")
SOURCE_ID = re.compile(r"^S[0-9]+$")
KEY = re.compile(r"^[a-z][a-z0-9_]*$")
PRODUCT_ID = re.compile(r"^[a-z0-9][a-z0-9-]*$")


def _date(text):
    try:
        return datetime.date.fromisoformat(text)
    except (TypeError, ValueError):
        return None


def _facts(doc):
    """Yield (where, fact) for every fact object that is present and is an object."""
    site, company = doc.get("site", {}), doc.get("company", {})
    for name in ("markets", "languages", "origin"):
        yield f"site.{name}", site.get(name)
    inquiry = site.get("inquiry", {}) if isinstance(site.get("inquiry"), dict) else {}
    yield "site.inquiry.target", inquiry.get("target")
    if "fields" in inquiry:
        yield "site.inquiry.fields", inquiry["fields"]
    for name in ("name", "business"):
        yield f"company.{name}", company.get(name)
    for index, item in enumerate(company.get("facts") or []):
        yield f"company.facts[{index}]", item
    for p, product in enumerate(doc.get("products") or []):
        if isinstance(product, dict):
            yield f"products[{p}].name", product.get("name")
            for index, item in enumerate(product.get("facts") or []):
                yield f"products[{p}].facts[{index}]", item
    for index, item in enumerate(doc.get("contact") or []):
        yield f"contact[{index}]", item


def check(doc):
    """Return a list of problems; empty means the fact sheet meets the contract."""
    if not isinstance(doc, dict):
        return ["the fact sheet must be an object"]
    problems = []
    if doc.get("contract_id") != CONTRACT_ID or doc.get("version") != VERSION:
        problems.append(f"contract_id and version must be {CONTRACT_ID} {VERSION}")
    for name, kind in (("sources", list), ("site", dict), ("company", dict), ("products", list), ("contact", list)):
        if not isinstance(doc.get(name), kind):
            problems.append(f"{name} is missing or has the wrong type")
    if problems:
        return problems

    kinds = {}
    for index, source in enumerate(doc["sources"]):
        where = f"sources[{index}]"
        if not isinstance(source, dict) or not SOURCE_ID.fullmatch(str(source.get("id"))):
            problems.append(f"{where}.id must look like S1")
            continue
        if source["id"] in kinds:
            problems.append(f"{where}.id repeats {source['id']}")
        if source.get("kind") not in SOURCE_KINDS:
            problems.append(f"{where}.kind must be one of {', '.join(SOURCE_KINDS)}")
        if not str(source.get("label") or "").strip():
            problems.append(f"{where}.label is empty")
        if "date" not in source or (source["date"] is not None and _date(source["date"]) is None):
            problems.append(f"{where}.date must be an ISO date or null")
        kinds[source["id"]] = source.get("kind")
    if not kinds:
        problems.append("at least one source is required")

    if not isinstance(doc["site"].get("inquiry"), dict) or doc["site"]["inquiry"].get("method") not in METHODS:
        problems.append(f"site.inquiry.method must be one of {', '.join(METHODS)}")
    if not isinstance(doc["company"].get("facts"), list):
        problems.append("company.facts must be an array")
    seen = set()
    for index, product in enumerate(doc["products"]):
        if not isinstance(product, dict) or not PRODUCT_ID.fullmatch(str(product.get("id"))):
            problems.append(f"products[{index}].id must be lowercase letters, digits and hyphens")
        elif product["id"] in seen:
            problems.append(f"products[{index}].id repeats {product['id']}")
        else:
            seen.add(product["id"])
        if isinstance(product, dict) and not isinstance(product.get("facts"), list):
            problems.append(f"products[{index}].facts must be an array")

    def refs(where, ids):
        if not isinstance(ids, list):
            problems.append(f"{where}.sources must be an array")
            return []
        for ref in ids:
            if ref not in kinds:
                problems.append(f"{where} cites unknown source {ref}")
        return [ref for ref in ids if ref in kinds]

    for where, fact in _facts(doc):
        if not isinstance(fact, dict) or not {"value", "status", "sources"} <= set(fact):
            problems.append(f"{where} must be a fact with value, status and sources")
            continue
        status = fact["status"]
        if status not in STATUSES:
            problems.append(f"{where}.status must be one of {', '.join(STATUSES)}")
            continue
        cited = refs(where, fact["sources"])
        keyed = re.search(r"(facts|contact)\[\d+\]$", where)
        if keyed and not (KEY.fullmatch(str(fact.get("key"))) and str(fact.get("label") or "").strip()):
            problems.append(f"{where} needs a key and a label")
        if status == "unknown":
            if fact["value"] is not None:
                problems.append(f"{where} is unknown and must have a null value")
        elif status == "conflict":
            candidates = fact.get("candidates")
            if not isinstance(candidates, list) or len(candidates) < 2:
                problems.append(f"{where} is a conflict and needs at least two candidates")
                continue
            values = []
            for c, candidate in enumerate(candidates):
                if not isinstance(candidate, dict) or "value" not in candidate or not refs(f"{where}.candidates[{c}]", candidate.get("sources")):
                    problems.append(f"{where}.candidates[{c}] needs a value and at least one known source")
                else:
                    values.append(json.dumps(candidate["value"], sort_keys=True, ensure_ascii=False))
            if len(values) == len(candidates) and len(set(values)) < 2:
                problems.append(f"{where} is a conflict but its candidates say the same thing")
        else:
            if fact["value"] is None:
                problems.append(f"{where} is {status} and must have a value")
            if not cited:
                problems.append(f"{where} is {status} and must cite a source")
            # "confirmed" is reserved for what the user said in the conversation.
            if status == "confirmed" and "user-statement" not in {kinds[r] for r in cited}:
                problems.append(f"{where} is confirmed but cites no user statement")

    for index, cert in enumerate(doc.get("certifications") or []):
        where = f"certifications[{index}]"
        if not isinstance(cert, dict) or not str(cert.get("name") or "").strip() or cert.get("state") not in CERT_STATES:
            problems.append(f"{where} needs a name and a state from {', '.join(CERT_STATES)}")
            continue
        refs(where, cert.get("sources"))
        until = cert.get("valid_until")
        if until is not None and _date(until) is None:
            problems.append(f"{where}.valid_until must be an ISO date or null")
        if cert["state"] == "valid" and _date(until) is None:
            problems.append(f"{where} is marked valid and needs a valid_until date")
    for index, customer in enumerate(doc.get("customers") or []):
        where = f"customers[{index}]"
        if not isinstance(customer, dict) or not str(customer.get("name") or "").strip() or customer.get("consent") not in CONSENT:
            problems.append(f"{where} needs a name and a consent value from {', '.join(CONSENT)}")
            continue
        refs(where, customer.get("sources"))
        if customer["consent"] == "written" and not str(customer.get("scope") or "").strip():
            problems.append(f"{where} has written consent and must state its scope")
    for index, asset in enumerate(doc.get("assets") or []):
        if not isinstance(asset, dict) or not str(asset.get("path") or "").strip() or asset.get("owner") not in OWNERS:
            problems.append(f"assets[{index}] needs a path and an owner from {', '.join(OWNERS)}")
    return problems


def plan(doc, as_of=None):
    """Say whether a draft can start, and what the conservative rules leave out. Call only on a fact sheet that passes check()."""
    as_of = as_of or datetime.date.today()
    dates = {s["id"]: _date(s["date"]) for s in doc["sources"]}
    facts = dict(_facts(doc))
    missing = [where for where in ("company.name", "company.business", "site.markets", "site.languages",
                                   "site.origin", "site.inquiry.target") if facts[where]["status"] == "unknown"]
    usable = [p for p in doc["products"] if p["name"]["status"] != "unknown" and any(f["status"] != "unknown" for f in p["facts"])]
    if not usable:
        missing.append("products: at least one product with a name and one known fact")

    ask, conservative = [], []
    for where, fact in facts.items():
        if fact["status"] != "conflict":
            continue
        if fact.get("critical"):
            ask.append({"where": where, "reason": "sources disagree and a wrong choice has safety or contract consequences"})
            continue
        dated = [(max((dates[s] for s in c["sources"] if dates[s]), default=None), c) for c in fact["candidates"]]
        newest = max((d for d, _ in dated if d), default=None)
        winners = [c for d, c in dated if d == newest] if newest else []
        if len(winners) == 1 and all(d for d, _ in dated):
            conservative.append({"where": where, "use": winners[0]["value"], "rule": "newer source"})
        else:
            conservative.append({"where": where, "use": None, "rule": "sources cannot be ordered by date: use the one that promises the buyer less"})

    excluded = []
    for cert in doc.get("certifications") or []:
        until = _date(cert.get("valid_until"))
        if cert["state"] != "valid":
            excluded.append({"item": cert["name"], "reason": f"certificate state is {cert['state']}"})
        elif until < as_of:
            excluded.append({"item": cert["name"], "reason": f"certificate expired on {until.isoformat()}"})
    for customer in doc.get("customers") or []:
        if customer["consent"] != "written":
            excluded.append({"item": customer["name"], "reason": f"customer consent is {customer['consent']}"})
    for asset in doc.get("assets") or []:
        if asset["owner"] != "own":
            excluded.append({"item": asset["path"], "reason": f"asset owner is {asset['owner']}"})

    pending = sorted(where for where, fact in facts.items() if fact["status"] in ("provided", "extracted"))
    decision = "needs-input" if missing else "ask-first" if ask else "draft"
    return {"decision": decision, "missing": missing, "ask": ask, "conservative": conservative,
            "excluded": excluded, "pending_confirmation": pending, "as_of": as_of.isoformat()}


def main(argv):
    if len(argv) not in (2, 3):
        print("usage: validate.py FACT_SHEET.json [AS_OF_DATE]", file=sys.stderr)
        return 2
    doc = json.loads(Path(argv[1]).read_text(encoding="utf-8"))
    problems = check(doc)
    for problem in problems:
        print("-", problem)
    if problems:
        print(f"{CONTRACT_ID} {VERSION}: {len(problems)} problem(s)")
        return 1
    print(json.dumps(plan(doc, _date(argv[2]) if len(argv) == 3 else None), indent=2, ensure_ascii=False))
    print(f"{CONTRACT_ID} {VERSION}: structure ok (well formed is not verified; the plan runs nothing)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
