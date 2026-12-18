---
name: courier-dispute
description: Draft a courier payout-mismatch dispute for Bangladesh COD deliveries. Use when a courier payout, COD remittance or delivery-charge deduction does not match the seller's records and a clear dispute message with evidence is needed.
version: 0.1.0
license: MIT
---

# Courier Payout Dispute

## When to Use

A payout is short, a parcel shows delivered but unpaid, a return charge looks wrong, or the courier asks for supporting details.

## Inputs

- Consignment / tracking IDs and dates as supplied
- Expected COD amount, amount received and the difference, from the seller's records
- Courier name and the channel used: email, support ticket or account manager

## Workflow

1. Build a small table: consignment ID, delivery date, expected amount, received amount, difference.
2. State the total difference once, plainly, with the period it covers.
3. Ask for a specific resolution: recheck, corrected statement or payment of the difference by a date the seller chooses.
4. Attach or list the evidence the seller actually has: statement export, delivery proof, payment screenshot.

## Guardrails

- Never invent courier data, consignment IDs, delivery dates or amounts.
- Never invent a price or charge; quote only figures from the seller's records.
- Stay factual and polite; do not threaten or accuse individual staff.
- If records are incomplete, list exactly which document is missing instead of guessing.

## Output Format

A dispute message with subject line, the mismatch table, total difference, evidence list and a specific resolution request, plus a short Bangla version if the courier channel prefers Bangla.

## Examples

Fictional example: 3 consignments, expected 4,500 taka, received 3,900 taka, difference 600 taka — table first, then one clear request to recheck and confirm.
