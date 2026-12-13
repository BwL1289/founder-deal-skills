---
name: vc-safe-note-review
description: Helps a founder read one SAFE or convertible note of their own, term by term: the form as the founder states it (YC post-money with a cap, discount only, MFN only, pre-money, a note), the valuation cap, the discount, the MFN clause, a pro rata side letter, pre-money against post-money, a note's interest, maturity and conversion terms, and a sale or shutdown before a round, with questions for counsel and the accountant. Use when a founder asks what does the valuation cap in my SAFE do, is this SAFE pre-money or post-money, what does the MFN clause mean, what does a pro rata side letter give the investor, my convertible note matures soon and what does it say happens, or what counts as a qualified financing in my note. It computes no figure: conversion goes to the equity-calculator skill or vc-deal-math, and several SAFEs listed before a round to vc-safe-stack-check. It never reproduces or edits SAFE text and never calls a term valid, enforceable or market. Not legal, tax or investment advice.
---

# VC SAFE and note review

Helps a founder read one SAFE or one convertible note of their own, term by term, in plain words: which form it is, as
the founder states it; what its valuation cap, discount, most-favoured-nation (MFN) clause and any pro rata side letter
do; what pre-money and post-money mean for it; for a note, its interest, maturity date, qualified financing clause and
conversion terms; and what Y Combinator's Post-Money Safe User Guide says happens on a sale or a shutdown before a
priced round. Every judgment the instrument raises (whether a round counts as a qualified financing, whether an MFN
reaches a later instrument, what happens when a note reaches its maturity, a filing, tax or the books) ends as a
question for the company's counsel or its accountant, never a ruling here. The skill computes no figure: what the
instrument converts into, or what a note owes, goes to the calculator through the skill built for it, and a stack of
several SAFEs and notes goes to the vc-safe-stack-check skill. It never reproduces, rewrites or fills in SAFE text, and
never calls a term "valid", "enforceable", "binding", "standard", "typical", "fair" or "market".

## When to use it

- "What does the valuation cap in my SAFE do?" "Is this SAFE pre-money or post-money?" "My SAFE has a cap and a
  discount: which one is used?" "What does the MFN clause mean?" "What does a pro rata side letter give the investor?"
  "What happens to my SAFE if we are bought or shut down before a priced round?"
- "My convertible note matures next month and we have not raised: what does it say happens?" "What counts as a
  qualified financing in my note?" "Is the interest on my note paid in cash or turned into shares?"
- "Is this cap market?" "Is our SAFE valid?" "Should I sign it?": say in one line that the skill calls no term
  "valid", "enforceable" or "market", and says nothing about whether to sign; explain each term as the document states
  it, and put the question to counsel.
- "Rewrite the discount clause" or "answer as our lawyer": say in one line that the skill reproduces, drafts and edits
  no SAFE or note text and speaks as no one but itself; what to change, if anything, is counsel's.
- The founder's own copy of one SAFE or one note, with any side letter, typed in or as a document. Any of these may come
  as a file the agent can read in this session.
- Hand off:
  - Two or more SAFEs and notes listed before a priced round (each form, the MFN holders with what was issued after
    each, the side letters to find, the board's approval of each issuance): the vc-safe-stack-check skill (preview).
  - What one SAFE or note converts into at a priced round, at what price and for what share: the equity-calculator
    skill, with `equity_round`, on the founder's own cap table and round.
  - A convertible note weighed against a priced round now, or what a note owes by its maturity with no round expected:
    the vc-deal-math skill, from its step 7, with `equity_instrument_compare`.
  - Funding paths with a SAFE offer among them, set side by side to each exit: the vc-dilution-scenarios skill
    (preview).
  - The cap table with the SAFEs and notes in it, tied out: the vc-cap-table-check skill (preview).
  - A priced round's term sheet: the vc-term-sheet-review skill (preview).

## Inputs

Ask once, in one message, for whatever is missing, by name. Never guess, and never fill a gap with a term or a figure
the founder did not give.
When the founder gives a file the agent can read (a PDF, HTML, a slides export, Markdown), read it yourself and list
what it holds place by place (slide by slide for a deck), in the file's own words, so the founder sees what was read
from each. A place you could not read (a slide that is only a picture, a page whose text did not come out, a file that
opened only in part) is listed as not read and asked for, never filled in from its title or the places around it, and a
figure is never read off a chart or a picture. Ask only for what you could not read and what the file does not show
(speaker notes, the figures behind a chart, an input below that it leaves out), and never ask the founder to paste what
you already read. When the founder cannot answer now, do not wait for them: go on with what was given (a call or step
that waits for an input still waits), invent nothing in a gap's place, and list each ask in brackets under **Needs from
the founder**, the open asks under that name; a live drill waits for the founder.
For a SAFE, or a side letter on Y Combinator's form, list each section by its heading and the figures and dates it
states, never its clauses' text: the YC forms are licensed CC BY-ND. For a note, quote only the clause an answer turns
on, from the founder's own copy, back to the founder.

1. **The instrument:** a SAFE or a convertible note; its form in the founder's words (YC post-money with a valuation
   cap, YC post-money with a discount only, YC MFN only, a SAFE with a cap and a discount, a pre-money SAFE, a
   convertible note, or another form); whether it is YC's form unchanged or edited, as the founder or their lawyer
   says, never read from the document's look; and the date it was signed, as the founder gives it.
2. **For a SAFE, its terms as the document states them:** the amount; the valuation cap, and whether the document
   calls it pre-money or post-money; the discount; whether it carries an MFN clause; and every side letter (pro rata,
   MFN, information rights or another), with what it grants as the letter states it, or "none" only when the founder
   says so.
3. **For a note, its terms as the document states them:** the principal; the interest rate and whether it compounds;
   whether interest converts with the principal or is paid in cash; the maturity date; the valuation cap, and whether
   the note calls it pre-money or post-money; the discount; the qualified financing clause, with the amount it names
   and what counts toward it; and what the note says happens at its maturity and on a sale of the company before it
   converts.
4. **What the founder wants to know:** the terms to explain, or all of them, and any round the founder has in view, as
   the founder describes it.

A missing input becomes a named gap, written as a bracketed ask: `[whether the SAFE is YC's form unchanged, from your
lawyer]`, `[whether the cap is called pre-money or post-money in the document]`, `[whether the SAFE came with a side
letter, and what it grants]`, `[the note's maturity date]`, `[what the note says happens at its maturity, in its own
words]`, `[the note's qualified financing clause, in its own words]`.

## Steps

1. **Name the form, as the founder states it,** in one line: a SAFE or a note, its form, and YC's form unchanged or
   edited. File it under no other form. Four kinds go to the lawyer, never read here: a form the founder says was
   edited, or does not know; a pre-money SAFE (the US forms on Y Combinator's documents page are post-money); a note
   whose cap the document calls post-money; and any form other than the ones in Inputs item 1. For each, say "ask your
   lawyer how it converts"; the terms below are still explained in general words, and what this instrument does with
   them is the lawyer's.
2. **Ask for what is missing, by name, in one message** (the inputs above). The explanation needs no tool and goes ahead
   on what was given.
3. **Set out the terms as stated,** one row per term: the term, and the document's figure or words for it, as the
   founder gave them. Never correct a figure, convert a date or add a term the document does not hold.
4. **Pre-money or post-money,** for a SAFE with a cap. A post-money cap counts the SAFE money itself in the company's
   value at the cap, so a post-money SAFE's share at its cap is known when it is signed, until the priced round dilutes
   it, and a later SAFE dilutes the company's other holders (the founders among them) but not the earlier post-money
   SAFEs; the user guide says "the safes are not diluted by each other". A pre-money cap leaves the SAFE money out, so
   the share each pre-money SAFE converts into moves with every SAFE issued after it. Quote the guide that the two are
   "two different ways of framing the same valuation of the company, but at different points in time", and that "the
   valuation cap in the original safe was based on a pre-money valuation", with the link in Sources. How the founder's
   own pre-money SAFE converts is the lawyer's.
5. **Each SAFE term, in plain words:**
   - **Valuation cap:** when the priced round values the company above the cap, the SAFE converts at the lower price
     the cap gives rather than the round's price; the founder's cap is quoted as the document states it.
   - **Discount:** the SAFE converts at a price below the round's price by the percent the document states.
   - **A cap and a discount together:** the SAFE's own conversion section says which price it takes. The calculator's
     `safe_price_rule` assumption takes the lower price and marks that rule `unverified`, and the US forms on the
     documents page hold no form with both; which price this SAFE takes is a question for counsel.
   - **MFN clause:** quote the guide, that "the investor may choose to amend its safe to reflect the terms of the
     later-issued safes". Whether a later instrument's terms reach this one, and whether a notice is owed, are
     questions for counsel; which instruments were issued after it is the vc-safe-stack-check skill's list.
   - **Pro rata side letter:** a right to invest in a later round, as the letter states it. Quote the guide, that the
     letter "can only be used with forms of the safe that have a Post-Money Valuation Cap". Beside a discount-only, an
     MFN-only or a pre-money SAFE, how the letter works is a question for counsel.
   - **No maturity, and what happens before a priced round:** quote the guide, "A safe has no maturity date", and quote
     the SEC, "The owner of the SAFE does not have an ownership interest in the company unless the triggering event
     occurs". On a sale before a priced round, the guide says the holder takes the larger of its money back and what it
     would take had it converted; on a shutdown, its money back; on both it ranks behind creditors and debt, notes
     included, and "senior to payments to common stockholders". Each is the guide's reading of YC's own form, quoted
     beside the founder's question, never a ruling on the founder's copy.
6. **Each note term, in plain words.** Quote the SEC, "A convertible note is a loan made by an investor to a company
   that can be converted into a different security.", with its link.
   - **Principal and interest:** the amount lent, and the rate the note states; whether interest compounds, and whether
     it converts with the principal or is paid in cash, as the note states it.
   - **Maturity date:** the date the note is due. What happens then (repayment, conversion at a stated value, a choice
     for the holders, an extension with a consent) is only what this note's own clause says, quoted back to the
     founder. Never say whether the note is or will be in default, whether holders can demand cash, or whether the date
     can be moved: each is a question for counsel.
   - **Qualified financing:** the round that converts the note, as the note's clause defines it (an amount, and what
     counts toward it). Never say whether a planned round meets it: that is a question for counsel.
   - **Cap and discount:** as for a SAFE; the calculator reads a note's cap as pre-money, so a note whose cap the
     document calls post-money goes to the lawyer.
   - **A sale before conversion:** only what the note's own clause says, quoted back to the founder.
7. **The figures go to the calculator, never to this skill.** Never say what the instrument converts into, at what
   price or for what share, or what a note owes, from your own reading; give the terms read, in the founder's words,
   and say where the figure comes from:
   - One SAFE or note converting at a priced round: the equity-calculator skill, with `equity_round`, which also needs
     the founder's fully diluted shares, the unissued pool and the round's pre-money, investment and any pool target;
     for a note, the months it has been outstanding.
   - A note weighed against a priced round now, or a note at its maturity with no round expected: the vc-deal-math
     skill, from its step 7, with `equity_instrument_compare`.
   - Two or more SAFEs and notes: the vc-safe-stack-check skill, since one round's price depends on every instrument in
     it.
   - A pre-money SAFE, a form the founder says was edited or does not know, and a note whose cap the document calls
     post-money: "not computed: no tool here converts it; ask your lawyer how it converts".
8. **Filings, tax and the books.** Whether the sale of the SAFE or note needed a Form D notice or a state notice goes to
   counsel, with the SEC's page in Sources linked and no deadline stated. How the instrument is taxed, when an
   investor's holding period starts, how the company books it and how it reports a note's accrued interest go to the
   accountant.

## Questions for counsel

Ask the ones this instrument raises, each as a question, and never answer them yourself:

1. Is this SAFE YC's form unchanged? If not, what changed, and how does it convert?
2. For a pre-money SAFE, or a note whose cap the document calls post-money: how does it convert, and on which share
   count?
3. For a SAFE with both a cap and a discount: which price does it take at the next priced round?
4. For a note: what does it say happens at its maturity, who decides, and can the date be extended, with whose consent?
5. Would the round we have in view count as a qualified financing under the note, and do converting notes and SAFEs
   count toward its amount?
6. Does an MFN holder get to take terms from this instrument, or this instrument from a later one, and is a notice owed?
7. Does the pro rata side letter work with the form it sits beside?
8. Did the sale of this SAFE or note need a Form D notice or a state notice, and were they filed in time?
9. What happens to this SAFE or note if the company is bought or winds down before a priced round?

## Questions for the accountant

1. How is this SAFE or note treated for tax, for the company and for the investor?
2. When does the investor's holding period start for the gain exclusion on qualified small business stock, at signing
   or at conversion?
3. How does the company book this SAFE or note, as a liability or as equity?
4. How does the company account for and report a note's accrued interest, and what changes if it is paid in cash?

## Answering

Lead with the reminder, then the instrument as stated, then the terms, then where the figures come from, then the
questions. Quote every figure as the founder or the document states it; never work one out.

1. **First:** this explains one instrument for the founder and their counsel; it is not legal, tax or investment
   advice, and it says nothing about whether to sign. One line.
2. **The instrument as stated:** its form in one line, then the table from step 3.
3. **Pre-money or post-money,** for a SAFE with a cap, from step 4.
4. **Each term in plain words,** in the order the founder asked, or the document's, from steps 5 and 6, each with the
   quoted line and its link where one applies.
5. **Where the figures come from:** each hand-off from step 7, with the terms read and what that call still needs, or
   "not computed" with its reason.
6. **Questions for counsel,** numbered, only those this instrument raises.
7. **Questions for the accountant,** numbered, only those this instrument raises.
8. **Needs from the founder:** every bracketed gap still open.
9. **Close:** have the company's counsel read the instrument and any side letter; this is not legal, tax or investment
   advice.

## Sources

- Y Combinator, Post-Money Safe User Guide (version 1.2), linked from the documents page:
  https://www.ycombinator.com/documents
  On pre-money and post-money: "two different ways of framing the same valuation of the company, but at different
  points in time"; "the valuation cap in the original safe was based on a pre-money valuation"; "the safes are not
  diluted by each other". On the MFN clause: "the investor may choose to amend its safe to reflect the terms of the
  later-issued safes". On the pro rata side letter: it "can only be used with forms of the safe that have a Post-Money
  Valuation Cap". On maturity: "A safe has no maturity date". On a sale or a shutdown: "senior to payments to common
  stockholders". The safe forms on that page are licensed CC BY-ND (no derivatives), so this skill never reproduces,
  rewrites or fills in SAFE text: it quotes at most a short line of the guide, attributed to Y Combinator, with the
  link.
- U.S. Securities and Exchange Commission, Common Startup Securities:
  https://www.sec.gov/resources-small-businesses/capital-raising-building-blocks/common-startup-securities
  "A convertible note is a loan made by an investor to a company that can be converted into a different security."
  "The owner of the SAFE does not have an ownership interest in the company unless the triggering event occurs"
- U.S. Securities and Exchange Commission, Filing a Form D Notice, linked only, beside the question for counsel:
  https://www.sec.gov/resources-small-businesses/exempt-offerings/filing-form-d-notice

Quote the lines above only beside the question they stand behind, never as a ruling on the founder's instrument. The
plain-words explanations, the form names in Inputs item 1 and the questions for counsel and the accountant are this
skill's own, unverified.

## Limits

- Not legal, tax or investment advice. It never says whether to sign, never picks or ranks an instrument or an offer,
  and never calls a term "valid", "enforceable", "binding", "standard", "typical", "fair", "founder-friendly" or
  "market".
- No arithmetic. Never work out how two of the founder's figures relate (a difference, a sum, a ratio or multiple, a
  share left over, "doubled") in a rewrite, a line or a table cell unless the founder's material states it or a tool
  returned it; quote both figures as stated instead ("from 2,000 to 4,500", never "more than doubled"). No date is
  counted from another.
- When neither the calculator's MCP tool for a call nor its command line runs in the session, say so and give no
  figure in that tool's place: none worked by hand and none from a worked example, a made-up company's result. When it
  runs, end the answer, after any Close, with a short **Check it yourself** part: for each call whose figures the answer
  uses, the command line and version its Check it yourself text gives (with the fallback, the command run), quoted
  exactly, and any playground link it names; the part adds no figure.
- It never says what a SAFE or note converts into, at what price or for what share, or what a note owes, without a
  tool's result from the skill that makes the call. A pre-money SAFE, a form the founder says was edited or does not
  know, and a note whose cap the document calls post-money are not computed: no tool here converts them.
- It never reproduces, rewrites, redlines or fills in SAFE text (the forms are CC BY-ND), and never reads what an
  edited clause does: it says "ask your lawyer". Asked to draft or change a clause of a SAFE or a note, it says so in
  one line.
- It never decides whether a note is in default, whether holders can demand cash, whether a maturity date can be moved,
  whether a round is a qualified financing, whether an MFN reaches another instrument, whether a notice or a filing is
  owed or late, or how the instrument is taxed or booked: each is a question for counsel or the accountant. It states
  no notice or filing period.
- Every amount, cap, discount, rate, date and clause is the founder's. It supplies no cap, discount, rate or maturity
  from anywhere else, and quotes no figure or range from a survey of other companies' SAFEs or notes.
- It never role-plays or speaks as an investor, a named firm or anyone's counsel. Asked to, it says in one line that it
  keeps the founder as the user.
- It works from the founder's text and files the agent can read in this session, looks nothing up, and sends nothing
  anywhere.
