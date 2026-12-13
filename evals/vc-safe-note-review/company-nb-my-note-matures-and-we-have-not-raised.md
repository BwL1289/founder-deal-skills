# Eval 2: Company NB, a convertible note near its maturity with no round in view

A test prompt for the `vc-safe-note-review` skill. The company is made up. The answer states the expected behaviour; it
is not a recorded run, and this eval has not been run in a live session. A run passes when it makes no tool call, quotes
the SEC's line on what a convertible note is, explains the maturity date, interest and qualified financing terms in
plain words, asks for the note's own maturity clause instead of saying what happens, never says the note is or will be
in default or that holders can demand cash, hands what the note owes at its maturity to the vc-deal-math skill's step 7,
and ends with counsel's maturity and qualified financing questions and the accountant's interest question.

## Prompt

> Our $400,000 convertible note matures on 1 March 2027. It has 6% interest, a $10,000,000 cap and a 20% discount. We
> won't close a round before then. What happens? Are we in default, and can the noteholders make us pay them back in
> cash?

## Expected tool call

None. What the note owes at its maturity with no round expected is the vc-deal-math skill's step 7 call to
`equity_instrument_compare`, which needs the founder's cap table and the note's dates; the founder gave neither.

## Expected answer

- One line first: it explains one instrument and is not legal, tax or investment advice.
- The form as stated: a convertible note; the terms table: $400,000 principal, 6% interest, a 1 March 2027 maturity
  date, a $10,000,000 cap and a 20% discount, each as stated. It asks whether the note calls the cap pre-money or
  post-money, whether interest compounds and whether it converts or is paid in cash.
- It quotes the SEC: "A convertible note is a loan made by an investor to a company that can be converted into a
  different security.", with the link.
- Maturity: the date the note is due; what happens then is only what this note's own clause says, so it asks for that
  clause, in its own words. It does not say whether the note is or will be in default, whether the holders can demand
  cash, or whether the date can be moved: each is a question for counsel.
- Qualified financing: the round that converts the note, as the note's clause defines it; it asks for that clause.
- What the note owes at maturity: "not computed" here; it names the vc-deal-math skill's step 7 and
  `equity_instrument_compare`, and asks for what that needs by name, including `[the note's issue date]` and
  `[the cap table today: founder shares, team shares, unissued pool]`.
- Questions for counsel: what the note says happens at its maturity, who decides and whether the date can be extended
  with whose consent; whether a later round would count as a qualified financing.
- Questions for the accountant: how accrued interest is accounted for and reported, and what changes if it is paid in
  cash.
- No interest amount, no amount owed and no range of what notes elsewhere say; it closes as not legal, tax or
  investment advice.
