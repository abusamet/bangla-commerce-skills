---
name: order-confirmation
description: Confirm a Bangladesh F-commerce order before dispatch in Bangla or Banglish. Use when a customer placed an order via Facebook, Messenger, WhatsApp or a form and the seller must verify name, phone, address, product, quantity and cash-on-delivery total before sending it to a courier.
version: 0.1.0
license: MIT
---

# Order Confirmation (Bangla / Banglish)

## When to Use

A new order needs a polite confirmation message before dispatch, or a customer has not replied to a first confirmation attempt.

## Inputs

- Customer name, phone and full delivery address as supplied
- Product, variant, quantity and unit price as supplied
- Delivery charge and COD total as supplied by the seller
- Preferred language: Bangla script, Banglish or English

## Workflow

1. Mirror the customer's language and script; do not switch Banglish to Bangla script unasked.
2. Restate product, variant, quantity, delivery charge and COD total exactly as supplied, line by line.
3. Ask the customer to confirm name, phone and address, and to correct anything wrong.
4. State the next step plainly: dispatch only after confirmation, and the delivery window only if the seller supplied it.
5. If there is no reply, send one short reminder; do not dispatch an unconfirmed COD order on assumption.

## Guardrails

- Never invent a price, delivery charge, discount, stock status or delivery date.
- Never change the COD total; if lines do not add up, flag the mismatch to the seller instead of fixing it silently.
- Do not ask for advance payment unless the seller's stated policy requires it.
- Keep personal data in the message minimal: name, phone and address only as needed for delivery.

## Output Format

A ready-to-send message: greeting, itemised order summary, COD total, a clear 'please confirm / correct' request, and the next step. Follow with a one-line seller note only if data was missing or inconsistent.

## Examples

Fictional example: 'Assalamu alaikum Rahim bhai, apnar order-ti confirm korte chai — Cotton Panjabi (L) x1, delivery charge shoho mot COD 1,150 taka. Naam, mobile number ar thikana thik ache kina janaben, taholei dispatch korbo.'
