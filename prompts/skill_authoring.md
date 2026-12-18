# Authoring a new skill

1. Scaffold: `python -m bangla_commerce_skills new my-skill --description "... Use when ..."`
2. The description is the trigger: name the task, the channel and the
   moment ("Use when ..."). Keep it under 1024 characters.
3. Workflow steps must be observable actions, not vibes.
4. Guardrails must include a "Never invent ..." line for prices/data and
   any domain rule (approvals, advance payments, privacy).
5. Output Format describes exactly what the user receives.
6. Examples use fictional data only.
7. `python -m bangla_commerce_skills lint --strict` must pass clean.
