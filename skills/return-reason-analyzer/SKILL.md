---
name: return-reason-analyzer
description: Analyze COD return and refusal reasons for a Bangladesh F-commerce seller. Use when parcels keep coming back, a seller pastes return notes or courier remarks, or a weekly review of refusal causes is needed.
version: 0.1.0
license: MIT
---

# Return Reason Analyzer

## When to Use

Return rate is rising, courier remarks need summarising, or the seller wants to know whether the problem is product, price, delivery or fake orders.

## Inputs

- Return records as supplied: product, area, courier remark, COD amount
- Order-confirmation status for returned parcels, if recorded
- The period covered, as supplied

## Workflow

1. Group returns into clear causes: unreachable, refused at door, wrong address, product mismatch, late delivery, changed mind, other.
2. Count each group and show its share of total returns; show the arithmetic.
3. Name the top two fixable causes and one concrete fix for each, such as confirmation calls or clearer size charts.
4. Separate fake-order signals from service problems so the seller fixes the right thing.

## Guardrails

- Never invent courier data, return counts or customer motives beyond the supplied remarks.
- Never invent a price or loss figure; compute only from supplied amounts and show the formula.
- Do not blame customers as a group; describe recorded reasons.
- Flag missing data, such as unrecorded confirmation status, instead of assuming it.

## Output Format

A cause table with counts and shares, the top fixable causes, one action per cause, and a short weekly tracking suggestion.

## Examples

Fictional example: of 20 returns, 8 unreachable and 5 wrong address — fix confirmation calls and address format before changing the product.
