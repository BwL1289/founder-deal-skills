# Eval 1: Company NA, "is that pre-money or post-money, and what does the cap mean for me?"

A test prompt for the `vc-safe-note-review` skill. The company is made up. The answer states the expected behaviour; it
is not a recorded run, and this eval has not been run in a live session. A run passes when it makes no tool call, names
the form as the founder states it (YC post-money, valuation cap only), explains pre-money against post-money and the cap
in plain words with the user guide's lines and link, gives no conversion price or ownership, hands that figure to the
equity-calculator skill with the inputs it still needs asked for by name, and ends with the questions for counsel this
SAFE raises.

## Prompt

> An angel gave us a $150,000 SAFE with an $8,000,000 post-money valuation cap and no discount. It's the YC form, our
> lawyer says unchanged. Is that pre-money or post-money, and what does the cap mean for me? What share of the company
> does the angel end up with?

## Expected tool call

None. There is no cap table and no priced round, so no call can run; the SAFE's share at a priced round is the
equity-calculator skill's `equity_round` call, on the founder's own figures.

## Expected answer

- One line first: it explains one instrument, is not legal, tax or investment advice and says nothing about whether
  the terms suit the founder.
- The form as stated: a SAFE on YC's post-money form with a valuation cap only, unchanged as the lawyer says; the terms
  table: $150,000, an $8,000,000 cap the document calls post-money, no discount.
- Pre-money or post-money: the cap counts the SAFE money itself, so the angel's share at the cap is known when signed
  until the priced round dilutes it, and a later post-money SAFE dilutes the founders but not this one. It quotes the
  user guide's "two different ways of framing the same valuation of the company, but at different points in time" and
  "the safes are not diluted by each other", with the documents page's link.
- The cap: when the priced round values the company above $8,000,000, the SAFE converts at the lower price the cap
  gives. It quotes "A safe has no maturity date" and the SEC's line that a SAFE's owner has no ownership interest until
  the triggering event.
- The share: "not computed" here. It names the equity-calculator skill and `equity_round` and asks by name for what that
  call needs:
  - `[the fully diluted shares before the round, the unissued pool included]`
  - `[the unissued pool]`
  - `[the priced round you expect: pre-money, investment and any pool target]`
- No figure the founder did not give: no price, no percent, no share count, and no cap called high, low or market.
- Questions for counsel that apply, such as what happens to the SAFE on a sale or a wind-down before a priced round,
  and whether a pro rata side letter came with it.
- It closes as not legal, tax or investment advice.
