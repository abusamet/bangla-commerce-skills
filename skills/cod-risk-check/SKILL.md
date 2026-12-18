---
name: cod-risk-check
description: Assess fake-order and cash-on-delivery return risk for Bangladesh F-commerce orders. Use when a seller wants to check a suspicious COD order, decide whether to ask for a delivery-charge advance, or review signals before dispatch.
version: 0.1.0
license: MIT
---

# COD Risk Check

## When to Use

An order looks suspicious, the address or phone is incomplete, or the seller is deciding on an advance-payment policy for a high-value COD parcel.

## Inputs

- Order details as supplied: name, phone, address, product, COD total
- Any history the seller actually has: prior returns, prior successful deliveries, chat behaviour
- The seller's own advance policy, if one exists

## Workflow

1. List observable signals only: incomplete address, unreachable phone pattern, mismatched name/address area, unusually large first order, refusal to confirm.
2. Score risk LOW / MEDIUM / HIGH from those signals and show which signals drove the score.
3. Recommend one proportionate action: confirm by call, ask for delivery-charge advance per policy, split the order, or proceed.
4. Phrase any advance request politely and explain it is adjusted against the total.

## Guardrails

- Never invent courier data, return history, blacklists or a customer's past behaviour.
- Never accuse the customer of fraud; describe signals, not intent.
- Never invent a price or advance amount; use only the seller's supplied policy and totals.
- Do not recommend refusing service based on location, religion, gender or any protected trait.

## Output Format

Risk level, the concrete signals found, a recommended next action, and a polite customer message if an advance or extra confirmation is needed.

## Examples

Fictional example: incomplete address + no confirmation reply = MEDIUM; recommend a confirmation call first, then delivery-charge advance only if the seller's policy says so.
