![Bangla Commerce Skills](assets/banner.svg)

# Bangla Commerce Skills

[![CI](https://github.com/abusamet/bangla-commerce-skills/actions/workflows/ci.yml/badge.svg)](https://github.com/abusamet/bangla-commerce-skills/actions/workflows/ci.yml)
[![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-0b1f3a)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/license-MIT-c9a227)](LICENSE)
[![Agent Skills](https://img.shields.io/badge/format-SKILL.md-0b1f3a)](#the-12-skills)
[![Tests](https://img.shields.io/badge/tests-56%20passing-c9a227)](#development)

**12 original [Agent Skills](https://agentskills.io) (`SKILL.md`) for Bangladesh
F-commerce and real-estate agent workflows — plus a stdlib-only Python
validator, linter, scaffolder, bundle installer, zip exporter and local web
catalog.** No dependencies, no API keys, works offline.

## Why

Bangladesh sellers run serious businesses inside Facebook, Messenger and
WhatsApp: COD orders confirmed in Banglish, fake-order risk judged by eye,
courier payouts reconciled by hand, plot leads qualified one question at a
time, kisti reminders sent politely in Bangla. Generic agent skills know none
of this. This pack encodes those workflows as portable `SKILL.md` files any
compatible agent (Claude, Codex, Copilot, `.agents`-style loaders) can use,
with one hard rule running through every skill:

> **Never invent a price, discount, stock status, delivery date, approval or
> courier record.** Use only facts the seller supplied — flag gaps instead of
> guessing.

## The 12 skills

| Skill | What it does | Bundle |
|---|---|---|
| [`order-confirmation`](skills/order-confirmation/SKILL.md) | Confirm a COD order in Bangla/Banglish before dispatch | fcommerce, agency |
| [`cod-risk-check`](skills/cod-risk-check/SKILL.md) | Fake-order signals, LOW/MEDIUM/HIGH risk, advance policy | fcommerce, agency |
| [`lead-followup`](skills/lead-followup/SKILL.md) | Property lead, one question at a time, HOT/WARM/COLD | real-estate, agency |
| [`courier-dispute`](skills/courier-dispute/SKILL.md) | Payout-mismatch dispute message with evidence table | fcommerce, agency |
| [`caption-writer`](skills/caption-writer/SKILL.md) | Bangla/Banglish/EN product captions, price only if supplied | all |
| [`installment-reminder`](skills/installment-reminder/SKILL.md) | Polite kisti due reminder in English or Bangla | real-estate, agency |
| [`price-objection-handler`](skills/price-objection-handler/SKILL.md) | "Dam beshi" replies without invented discounts | all |
| [`site-visit-booking`](skills/site-visit-booking/SKILL.md) | Confirm, remind and log plot/flat/office visits | real-estate, agency |
| [`return-reason-analyzer`](skills/return-reason-analyzer/SKILL.md) | Group COD returns by cause, name fixable problems | fcommerce, agency |
| [`ad-copy-bangla`](skills/ad-copy-bangla/SKILL.md) | Bangla/Banglish Facebook & Instagram ad variants | all |
| [`review-reply`](skills/review-reply/SKILL.md) | Professional public replies to reviews and complaints | all |
| [`stock-alert`](skills/stock-alert/SKILL.md) | Back-in-stock, low-stock and pre-order alerts | fcommerce, agency |

Every skill has YAML frontmatter (`name` matching its folder, a
trigger-rich `description`, `version`, `license`) and the same body shape:
**When to Use · Inputs · Workflow · Guardrails · Output Format · Examples**
(fictional data only).

![Architecture](assets/architecture.svg)

## Quickstart (verified)

```bash
git clone https://github.com/abusamet/bangla-commerce-skills.git
cd bangla-commerce-skills
PYTHONPATH=src python -m bangla_commerce_skills list
PYTHONPATH=src python -m bangla_commerce_skills lint --strict
PYTHONPATH=src python -m bangla_commerce_skills search kisti
```

Verified output on this repo:

```text
$ PYTHONPATH=src python -m bangla_commerce_skills lint --strict
0 error(s), 0 warning(s)

$ PYTHONPATH=src python -m bangla_commerce_skills search kisti
installment-reminder  Send a polite installment or kisti due reminder in English or Bangla. Use when a plot, flat, product or service installment is due soon or overdue and the seller needs a respectful reminder with amount, due date and payment options.
1 match(es) for 'kisti'

$ PYTHONPATH=src python -m bangla_commerce_skills bundles
agency: 12 skill(s): ad-copy-bangla, caption-writer, cod-risk-check, ...
fcommerce: 9 skill(s): order-confirmation, cod-risk-check, courier-dispute, ...
real-estate: 7 skill(s): lead-followup, site-visit-booking, installment-reminder, ...
```

Or install the CLI: `pip install .` then run `bangla-commerce-skills ...`
(the skills folder is found from `./skills`, or pass `--root path/to/skills`).

## Install into your agent

Pick a bundle profile — `fcommerce` (9 skills), `real-estate` (7) or
`agency` (all 12) — or install everything / a comma-separated subset.
`--dry-run` shows exactly what would be copied and writes nothing.

```bash
# Claude Code  -> .claude/skills/
PYTHONPATH=src python -m bangla_commerce_skills install --target claude --bundle fcommerce

# Codex        -> .codex/skills/
PYTHONPATH=src python -m bangla_commerce_skills install --target codex --bundle real-estate --dry-run

# Copilot      -> .github/skills/
PYTHONPATH=src python -m bangla_commerce_skills install --target copilot --skill caption-writer,ad-copy-bangla

# Generic agents standard -> .agents/skills/
PYTHONPATH=src python -m bangla_commerce_skills install --target agents --bundle agency
```

Verified dry-run:

```text
$ ... install --target claude --bundle real-estate --dry-run
would install: .claude/skills/lead-followup
would install: .claude/skills/site-visit-booking
...
7 skill(s) for claude
```

Existing skill folders are skipped unless you pass `--force`. Use
`--base <project-dir>` to install into another project, or `--dest <dir>` to
override the destination entirely.

## CLI reference

| Command | What it does |
|---|---|
| `list [--bundle X] [--json]` | List skills, or the JSON pack manifest |
| `show <name>` | Print one full `SKILL.md` |
| `search <keyword>` | Search name, description and body (exit 1 on no match) |
| `validate [dirs...]` | Errors: bad/overlong name, name≠folder, description >1024, missing Workflow/Guardrails/Output Format |
| `lint [--strict] [dirs...]` | Validate + warnings: no trigger wording, no "never invent" price guardrail, missing Inputs/Examples, thin body, unfinished markers |
| `new <name> [--description ...]` | Scaffold a skill that passes lint out of the box |
| `install --target claude\|codex\|copilot\|agents` | Copy a bundle/subset into the agent's skills folder |
| `bundles` | Show the three bundle profiles |
| `export [--format json\|zip] [--output f]` | Pack manifest with SHA-256 digests, or a zip of skills + manifest |
| `version-check [--against pack.json] [--strict]` | Show versions, or diff added/removed/changed vs an earlier export |
| `serve [--host 127.0.0.1] [--port 8765]` | Local navy/gold web catalog: browse, search, read skills |

### Browse the catalog

```bash
PYTHONPATH=src python -m bangla_commerce_skills serve
# Catalog: http://127.0.0.1:8765/  (Ctrl+C to stop)
```

Search filters by keyword (`/?q=courier`), each skill opens at
`/?skill=lead-followup`. Stdlib `http.server` only, localhost by default.

### Author your own skill

```bash
PYTHONPATH=src python -m bangla_commerce_skills new delivery-update \
  --description "Send a delivery status update. Use when a parcel is delayed."
PYTHONPATH=src python -m bangla_commerce_skills lint --strict skills/delivery-update
```

See [`prompts/skill_authoring.md`](prompts/skill_authoring.md) for the house
rules, [`prompts/system_agent.md`](prompts/system_agent.md) for a system
prompt that pairs with the pack, and
[`prompts/automation_workflow.md`](prompts/automation_workflow.md) for
order-desk / lead-desk / content-desk recipes.

### Track pack changes

```bash
PYTHONPATH=src python -m bangla_commerce_skills export --output pack-v0.1.0.json
# ...later, after updating skills...
PYTHONPATH=src python -m bangla_commerce_skills version-check --against pack-v0.1.0.json --strict
# added: ... / removed: ... / changed: ... / unchanged: ...
```

## Limitations (honest)

- Skills are instructions, not automation: an agent drafts, a human seller
  still approves and sends. Nothing here messages customers by itself.
- The validator parses simple `key: value` frontmatter (quoted values and
  indented continuations included); it is not a full YAML parser.
- Install targets follow the common project-folder conventions
  (`.claude/skills`, `.codex/skills`, `.github/skills`, `.agents/skills`);
  if your agent version expects a different folder, use `--dest`.
- `serve` is a local browsing aid with no authentication — keep it on
  localhost.
- Examples are fictional. Prices, totals and names in skills/examples are
  invented for illustration and must be replaced with the seller's real,
  supplied facts at runtime.

## Roadmap

- [ ] Bangla-script variants of the highest-traffic skills
- [ ] More bundles (e.g. `restaurant`, `fashion-page`) as skills are added
- [ ] `install --global` for user-level agent skill folders
- [ ] Skill quality scoring in `lint` (trigger coverage, example count)
- [ ] Community skill submissions with the same lint gate in CI

## Development

```bash
PYTHONPATH=src python -m unittest discover -s tests -v   # 56 tests
PYTHONPATH=src python examples/demo.py
```

Python 3.11–3.13 in CI, standard library only, typed code, src layout.
Contributions welcome — see [CONTRIBUTING.md](CONTRIBUTING.md).

## License

MIT © 2026 Abu Samet Ibna Haque. See [LICENSE](LICENSE).
