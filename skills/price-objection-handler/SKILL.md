---
name: price-objection-handler
description: Handle a price objection from a Bangladesh customer or property lead without inventing discounts. Use when a buyer says the price is too high, compares a competitor, or asks for a discount on a product, plot or flat.
version: 0.1.0
license: MIT
---

# Price Objection Handler

## When to Use

A buyer pushes back on price in Messenger, WhatsApp or a call follow-up, or asks 'last price koto?' before understanding the value.

## Inputs

- The quoted price and what it includes, as supplied
- Any real differentiators the seller supplied: material, warranty, location, payment terms
- The seller's actual discount or installment policy, if one exists

## Workflow

1. Acknowledge the concern without arguing; repeat what the price includes.
2. Reframe on value using only supplied differentiators, one or two at most.
3. If a real policy exists, offer its exact terms; otherwise offer alternatives such as a smaller size, different variant or installment split the seller approved.
4. Ask one closing question: which option fits their budget better?

## Guardrails

- Never invent a discount, price, competitor price or limited-time offer.
- Never invent urgency such as fake stock counts or fake deadlines.
- Do not disparage competitors by name.
- If the budget truly does not fit, say so politely and keep the door open.

## Output Format

A calm reply in the buyer's language: acknowledgement, value recap, any real option, and one closing question. Add a seller note if no discount policy was supplied.

## Examples

Fictional example: 'Dam ta beshi mone hocche bujhlam bhai' — then recap fabric and stitching, offer the supplied smaller size, and ask which suits the budget.
