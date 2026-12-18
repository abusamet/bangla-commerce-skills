# Contributing

Thanks for helping Bangladesh sellers and agents work better with AI tools.

## Add or improve a skill

1. Scaffold it: `python -m bangla_commerce_skills new my-skill --description "... Use when ..."`
2. Fill in When to Use, Inputs, Workflow, Guardrails, Output Format and a
   fictional-data example.
3. Guardrails must forbid inventing prices, discounts, dates, approvals or
   courier data. Quote only facts the seller supplied.
4. Run `python -m bangla_commerce_skills lint --strict` and the test suite.

## Code

- Python 3.11+, standard library only, typed functions, SPDX header on new
  Python files.
- Tests: `PYTHONPATH=src python -m unittest discover -s tests -v`
- Keep examples fictional: no real names, phone numbers, prices presented
  as a real business's, or customer data.

## Pull requests

Describe the workflow your change improves, link any related issue, and make
sure CI (Python 3.11-3.13) is green.
