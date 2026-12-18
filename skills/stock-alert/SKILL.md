---
name: stock-alert
description: Write a back-in-stock, low-stock or pre-order alert for Bangladesh F-commerce customers. Use when a sold-out product returns, sizes are running low, or a waitlist of interested customers should be notified first.
version: 0.1.0
license: MIT
---

# Stock Alert Message

## When to Use

A popular product or size is back, stock is genuinely low, or pre-orders are opening for an upcoming batch.

## Inputs

- Product, variant and sizes actually available, as supplied
- Price and delivery terms only if supplied
- Waitlist source: comments, inbox requests or a form, as supplied

## Workflow

1. Open with the news in the customer's language: back in stock, last sizes, or pre-order open.
2. List exactly which variants and sizes are available; do not imply the full range returned.
3. Give the order steps in one line: inbox name, phone and address.
4. Set a reply window only if the seller supplied a real deadline.

## Guardrails

- Never invent a price, stock count, scarcity claim or deadline.
- Never message people who did not ask to be notified, beyond the page's normal audience.
- Do not promise a size will be held without the seller's stated booking policy.
- Correct the alert promptly if stock information changes.

## Output Format

A ready-to-send alert message and a shorter page-post version, each with available variants, supplied price if any, and clear order steps.

## Examples

Fictional example: 'L size abar stock e esheche' with the two colours actually available and inbox order steps.
