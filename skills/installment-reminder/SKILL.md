---
name: installment-reminder
description: Send a polite installment or kisti due reminder in English or Bangla. Use when a plot, flat, product or service installment is due soon or overdue and the seller needs a respectful reminder with amount, due date and payment options.
version: 0.1.0
license: MIT
---

# Installment (Kisti) Reminder

## When to Use

An installment due date is approaching, a payment is a few days late, or a customer asked how much is due and where to pay.

## Inputs

- Customer name, installment number and amount as supplied
- Due date and any late-fee rule exactly as the agreement states
- Payment methods the seller accepts, as supplied

## Workflow

1. Greet politely and reference the agreement or product in one line.
2. State installment number, amount and due date exactly as supplied.
3. List accepted payment methods and ask for a screenshot or transaction ID after payment.
4. If overdue, stay respectful: note the days overdue and any contractual late fee only if the agreement states it.
5. Offer a human contact for hardship or rescheduling discussion; do not negotiate terms yourself.

## Guardrails

- Never invent a price, amount, due date, late fee or payment account number.
- Never threaten cancellation or legal action unless the seller supplied that exact policy wording.
- Do not share one customer's payment details with another person.
- Keep the tone respectful in both Bangla and English versions.

## Output Format

A ready-to-send reminder in the requested language with amount, due date, payment options and a confirmation request, plus a shorter follow-up version for a second reminder.

## Examples

Fictional example: 'Assalamu alaikum, apnar 7th kisti 30,000 taka agami 10 tarikh due. Payment kore screenshot pathale confirm kore dibo, in sha Allah.'
