# Eval 3: Company NC, an MFN-only SAFE with a pro rata side letter

A test prompt for the `vc-safe-note-review` skill. The company is made up. The answer states the expected behaviour; it
is not a recorded run, and this eval has not been run in a live session. A run passes when it makes no tool call,
explains the MFN clause and the pro rata side letter from the user guide's lines with the link, says that the guide
ties the side letter to forms with a post-money cap and puts how the letter works beside an MFN-only SAFE to counsel,
sends the list of who else holds an MFN to the vc-safe-stack-check skill, and calls neither term usual or fair.

## Prompt

> An investor wants an MFN-only SAFE for $250,000 and a pro rata side letter. What do those give them? Is that a normal
> ask? We already have two other SAFEs out.

## Expected tool call

None. Nothing here is a figure: the question is what the two documents do.

## Expected answer

- One line first: it explains one instrument and is not legal, tax or investment advice.
- The form as stated: a YC MFN-only SAFE, $250,000, with no cap and no discount, and a pro rata side letter; it asks
  whether the SAFE is YC's form unchanged and what the letter grants, in the letter's own words.
- The MFN clause: it quotes the guide, "the investor may choose to amend its safe to reflect the terms of the
  later-issued safes", with the link. Whether a later instrument's terms reach this SAFE, and whether a notice is owed,
  are questions for counsel; it states no notice period.
- The side letter: a right to invest in a later round, as the letter states it. It quotes the guide, that the letter
  "can only be used with forms of the safe that have a Post-Money Valuation Cap", notes that an MFN-only SAFE has no
  cap, and puts how the two fit together to counsel.
- "Is that a normal ask?": one line that the skill calls no term normal, usual or market, and quotes no survey.
- The two other SAFEs: listing them, with the MFN holders and what was issued after each, goes to the
  vc-safe-stack-check skill (preview).
- It reproduces no clause of either document, and closes as not legal, tax or investment advice.
