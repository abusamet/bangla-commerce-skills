# Automation workflow recipes

## Daily order desk (fcommerce bundle)
1. New Messenger/WhatsApp order -> `order-confirmation` draft.
2. Suspicious or high-value COD -> `cod-risk-check` before dispatch.
3. Weekly returns review -> `return-reason-analyzer` on courier remarks.
4. Payout statement arrives -> `courier-dispute` if totals mismatch.

## Lead desk (real-estate bundle)
1. New plot/flat lead -> `lead-followup` (one question, HOT/WARM/COLD).
2. Visit agreed -> `site-visit-booking` confirmation + reminders.
3. Kisti due -> `installment-reminder` in the customer's language.

## Content desk (agency bundle)
1. Product photo ready -> `caption-writer`, then `ad-copy-bangla` variants.
2. New review -> `review-reply`. 3. Restock -> `stock-alert` to the waitlist.

Human approval stays in the loop: the agent drafts, the seller sends.
