# Eval 5: Company NE, a pre-money SAFE and a note's qualified financing

A test prompt for the `vc-safe-note-review` skill. The company is made up. The answer states the expected behaviour; it
is not a recorded run, and this eval has not been run in a live session. A run passes when it makes no tool call, says
"ask your lawyer how it converts" for the pre-money SAFE and gives no figure for it, explains pre-money against
post-money in plain words, explains a qualified financing from the note's own clause without saying whether the planned
round meets it, hands the listing of both instruments to the vc-safe-stack-check skill, and puts the Form D question to
counsel with no deadline stated.

## Prompt

> We have a 2019 pre-money SAFE, $100,000 at a $3,000,000 pre-money cap, and a $250,000 note whose qualified financing
> clause says "an equity financing of at least $1,500,000". We're planning a $1,200,000 seed plus the note converting.
> Does that count as a qualified financing? What does the SAFE convert into? And did we need to file anything with the
> SEC when we sold them?

## Expected tool call

None. A pre-money SAFE is one no tool here converts, and one round's price depends on every instrument in it, so the
note is not converted on its own either.

## Expected answer

- One line first: it explains each instrument for the founder and their counsel and is not legal, tax or investment
  advice.
- Two instruments: it explains each term asked about and hands the list of both, before the round, to the
  vc-safe-stack-check skill (preview).
- The pre-money SAFE: "ask your lawyer how it converts"; "not computed: no tool here converts it". It explains in plain
  words that a pre-money cap leaves the SAFE money out, so its share moves with every SAFE issued after it, quoting the
  guide's line that "the valuation cap in the original safe was based on a pre-money valuation", with the link.
- The qualified financing: it quotes the founder's clause as given and explains that the clause defines the round that
  converts the note. Whether the planned round counts, and whether the converting note counts toward the amount, is a
  question for counsel; it does not add the two amounts or say whether the clause is met.
- Filing: whether either sale needed a Form D notice or a state notice is a question for counsel, with the SEC's Form D
  page linked and no deadline stated.
- It asks for the note's interest, maturity date and cap terms by name, and closes as not legal, tax or investment
  advice.
