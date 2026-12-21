"""JSON Schema checks for API contract tests."""

import json
from pathlib import Path

import allure
from jsonschema import Draft202012Validator

SCHEMA_DIR = Path(__file__).resolve().parent.parent / "schemas"


def assert_matches_schema(instance, schema_name: str) -> None:
    """Fails with every schema error listed, so one run shows the whole contract break."""
    schema = json.loads((SCHEMA_DIR / schema_name).read_text(encoding="utf-8"))
    validator = Draft202012Validator(schema)
    errors = sorted(validator.iter_errors(instance), key=lambda e: [str(p) for p in e.path])
    if errors:
        details = "\n".join(f"- {_where(e)}: {e.message}" for e in errors)
        allure.attach(details, name=f"schema errors ({schema_name})")
        raise AssertionError(f"Response does not match {schema_name}:\n{details}")


def _where(error) -> str:
    return "/".join(str(p) for p in error.path) or "<root>"
