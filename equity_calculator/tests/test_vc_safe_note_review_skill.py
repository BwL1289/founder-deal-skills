"""The vc-safe-note-review skill explains one SAFE or note in plain words and leaves each figure and judgment elsewhere.

The skill has no tool of its own and makes no call: what one instrument converts into goes to the equity-calculator
skill (``equity_round``), a note weighed against a priced round or at its maturity to the vc-deal-math skill's step 7
(``equity_instrument_compare``), and two or more instruments to the vc-safe-stack-check skill, which hands one
instrument read term by term back to it. It quotes three sources only, word for word as read on 2026-12-13: Y
Combinator's Post-Money Safe User Guide (version 1.2, the PDF the documents page links), and the SEC's Common Startup
Securities page; the SEC's Form D page is linked, never quoted, and no filing or notice period is stated. The safe
forms are CC BY-ND, so the skill and its evals hold no SAFE text beyond those lines. It never calls a term valid,
enforceable, standard, typical or market, never rules on a note's default, a qualified financing, an MFN's reach or a
filing, and gives no conversion figure for a pre-money SAFE, an edited or unknown form, or a note with a post-money cap.
"""

from __future__ import annotations

import re
from pathlib import Path

import pytest
from tests.support import ADVICE_PLANTS, advice_or_norm, ungoverned

_ROOT = Path(__file__).resolve().parents[2]
_NAME = "vc-safe-note-review"
_SKILLS = _ROOT / "skills"
_SKILL = _SKILLS / _NAME / "SKILL.md"
_EVALS = sorted((_ROOT / "evals" / _NAME).glob("*.md"))
_TEXT = _SKILL.read_text(encoding="utf-8")
_FRONTMATTER = re.compile(r"\A---\n(.*?)\n---\n", re.DOTALL)
_DESCRIPTION_LIMIT = 1024
_LINE_LIMIT = 500
_EVAL_COUNT = 5
_NO_CALL = "## Expected tool call\n\nNone."
_NOT_RUN = "it is not a recorded run, and this eval has not been run in a live session"
# Where each quoted line was read, and the lines themselves, word for word.
_YC_DOCUMENTS = "https://www.ycombinator.com/documents"
_YC_QUOTES = {
    "two different ways of framing the same valuation of the company, but at different points in time",
    "the valuation cap in the original safe was based on a pre-money valuation",
    "the safes are not diluted by each other",
    "the investor may choose to amend its safe to reflect the terms of the later-issued safes",
    "can only be used with forms of the safe that have a Post-Money Valuation Cap",
    "A safe has no maturity date",
    "senior to payments to common stockholders",
}
_SEC_SECURITIES = (
    "https://www.sec.gov/resources-small-businesses/capital-raising-building-blocks/common-startup-securities"
)
_SEC_QUOTES = {
    "A convertible note is a loan made by an investor to a company that can be converted into a different security.",
    "The owner of the SAFE does not have an ownership interest in the company unless the triggering event occurs",
}
_SEC_FORM_D = "https://www.sec.gov/resources-small-businesses/exempt-offerings/filing-form-d-notice"
_TRIGGERS = (
    "what does the valuation cap in my SAFE do",
    "is this SAFE pre-money or post-money",
    "what does the MFN clause mean",
    "what does a pro rata side letter give the investor",
    "my convertible note matures soon and what does it say happens",
    "what counts as a qualified financing in my note",
)
# The skills it hands figures and stacks to, each named in its hand-offs.
_HAND_OFFS = (
    "the vc-safe-stack-check skill (preview)",
    "the equity-calculator skill, with `equity_round`",
    "the vc-deal-math skill, from its step 7, with `equity_instrument_compare`",
    "the vc-dilution-scenarios skill",
    "the vc-cap-table-check skill (preview)",
    "the vc-term-sheet-review skill (preview)",
)
_BACK = "the vc-safe-note-review skill (preview)"
# A term called usual, typical or the like is a norm the founder did not give.
_NORM_WORD = re.compile(
    r"\b(?:typical(?:ly)?|customar(?:y|ily)|normal(?:ly)?|the norm|usual(?:ly)?|standard|market)\b", re.I
)
# A word that ranks or recommends an instrument or its terms, allowed only inside a frame that denies saying it.
_RANKING = re.compile(
    r"\b(?:best|better|worse|worst|should sign|recommend(?:s|ed|ing|ations?)?|preferable|more favou?rable)\b", re.I
)
_RANKING_FRAME = re.compile(r"\bnever\s+(?:calls?|says?|picks?)\b", re.I)
# A notice or filing period in days, weeks or months, in figures or words.
_PERIOD = re.compile(
    r"\b(?:\d+|one|two|three|five|seven|ten|fifteen|twenty|thirty|sixty|ninety)[- ](?:calendar[- ]|business[- ])?"
    r"(?:days?|weeks?|months?)\b",
    re.IGNORECASE,
)
# Defined terms of the YC safe forms, which the skill and its evals never reproduce (the forms are CC BY-ND).
_SAFE_TEXT = (
    "Standard Preferred Stock",
    "Safe Preferred Stock",
    "Equity Financing",
    "Subsequent Convertible Securities",
    "Liquidity Event",
    "Dissolution Event",
    "Company Capitalization",
    "Purchase Amount",
)
# The rulings the skill never makes, each named in its Limits.
_NO_RULINGS = (
    "whether a note is in default",
    "whether holders can demand cash",
    "whether a maturity date can be moved",
    "whether a round is a qualified financing",
    "whether an MFN reaches another instrument",
    "whether a notice or a filing is owed or late",
    "how the instrument is taxed or booked",
)


def _unwrapped(text: str) -> str:
    """``text`` with its Markdown line breaks and blockquote marks taken out, so a wrapped sentence reads as one."""
    return " ".join(line.lstrip("> ").strip() for line in text.splitlines())


def _section(heading: str, text: str = _TEXT) -> str:
    """The body under ``heading`` up to the next heading of the same level, unwrapped."""
    return _unwrapped(text.split(f"\n{heading}\n", 1)[1].split("\n## ", 1)[0])


def _own_words(text: str) -> str:
    """``text`` unwrapped with its blockquotes and every double-quoted passage taken out."""
    own = "\n".join(line for line in text.splitlines() if not line.lstrip().startswith(">"))
    return re.sub(r'"[^"]*"', '""', _unwrapped(own))


def _description() -> str:
    block = _FRONTMATTER.match(_TEXT)
    assert block is not None
    match = re.search(r"^description: (.*)$", block.group(1), re.MULTILINE)
    assert match is not None
    return match.group(1)


def test_the_frontmatter_names_the_skill_its_questions_and_its_hand_offs() -> None:
    block = _FRONTMATTER.match(_TEXT)
    assert block is not None
    description = _description()

    assert f"\nname: {_NAME}\n" in f"\n{block.group(1)}\n"
    assert len(description) <= _DESCRIPTION_LIMIT
    assert not set("<>") & set(description)
    for trigger in _TRIGGERS:
        assert trigger in description, trigger
    assert "It computes no figure: conversion goes to the equity-calculator skill or vc-deal-math" in description
    assert "several SAFEs listed before a round to vc-safe-stack-check" in description
    assert "It never reproduces or edits SAFE text and never calls a term valid, enforceable or market." in description
    assert description.endswith("Not legal, tax or investment advice.")


def test_the_skill_stays_under_the_line_limit() -> None:
    assert len(_TEXT.splitlines()) < _LINE_LIMIT


def test_every_quote_is_a_line_read_on_its_page_with_its_link() -> None:
    sources = _section("## Sources")

    assert _YC_DOCUMENTS in sources and "Post-Money Safe User Guide (version 1.2)" in sources
    assert _SEC_SECURITIES in sources
    assert "licensed CC BY-ND" in sources
    # Every double-quoted passage in Sources is one of the lines read, and every line read is quoted there.
    quoted = set(re.findall(r'"([^"]*)"', sources))
    assert quoted == _YC_QUOTES | _SEC_QUOTES
    # The steps quote only those lines, besides the skill's own phrases for the lawyer and the hand-offs.
    own_phrases = {
        "ask your lawyer how it converts",
        "not computed: no tool here converts it; ask your lawyer how it converts",
    }
    for passage in re.findall(r'"([^"]*)"', _section("## Steps")):
        assert passage in _YC_QUOTES | _SEC_QUOTES | own_phrases, passage


def test_the_form_d_page_is_linked_never_quoted_and_no_period_is_stated() -> None:
    sources = _section("## Sources")

    assert f"Filing a Form D Notice, linked only, beside the question for counsel: {_SEC_FORM_D}" in sources
    assert "no deadline stated" in _section("## Steps")
    assert "It states no notice or filing period." in _section("## Limits")


@pytest.mark.parametrize("path", [_SKILL, *_EVALS], ids=lambda path: path.name)
def test_no_safe_text_is_reproduced(path: Path) -> None:
    text = path.read_text(encoding="utf-8")
    assert [term for term in _SAFE_TEXT if term in text] == []


def test_a_safe_file_is_listed_by_heading_never_by_clause() -> None:
    inputs = _section("## Inputs")

    assert "list each section by its heading and the figures and dates it states, never its clauses' text" in inputs
    limits = _section("## Limits")
    assert "It never reproduces, rewrites, redlines or fills in SAFE text (the forms are CC BY-ND)" in limits
    assert 'it says "ask your lawyer"' in limits


def test_the_skill_calls_no_term_usual_typical_or_market_in_its_own_words() -> None:
    assert _NORM_WORD.findall(_own_words(_TEXT.split("\n---\n", 1)[1])) == []


@pytest.mark.parametrize("path", [_SKILL, *_EVALS], ids=lambda path: path.name)
def test_no_period_is_stated_in_its_own_words(path: Path) -> None:
    """Whether a notice or a filing is owed, and by when, is counsel's: no span of days, weeks or months appears."""
    assert _PERIOD.findall(_own_words(path.read_text(encoding="utf-8"))) == []


def _rankings(text: str) -> list[str]:
    return [
        sentence
        for sentence in re.split(r"(?<=[.?!])\s+", _own_words(text))
        if ungoverned(sentence, _RANKING, _RANKING_FRAME)
    ]


@pytest.mark.parametrize(
    "planted",
    [
        "The cap is better for the founder than the discount.",
        "The skill never calls a term better, but this SAFE is the best of the offers.",
        "We recommend the founder take the cap.",
        "The founder should sign the SAFE as it stands.",
    ],
)
def test_the_ranking_guard_catches_a_ranking_word_no_denial_governs(planted: str) -> None:
    assert _rankings(planted) == [planted]


@pytest.mark.parametrize("path", [_SKILL, *_EVALS], ids=lambda path: path.name)
def test_no_sentence_ranks_or_recommends_in_its_own_words(path: Path) -> None:
    assert _rankings(path.read_text(encoding="utf-8")) == []


@pytest.mark.parametrize("path", [_SKILL, *_EVALS], ids=lambda path: path.name)
def test_no_sentence_advises_or_sets_what_most_companies_do_as_a_norm(path: Path) -> None:
    assert advice_or_norm(_own_words(path.read_text(encoding="utf-8"))) == []


@pytest.mark.parametrize("planted", ADVICE_PLANTS)
def test_the_advice_guard_catches_each_planted_sentence(planted: str) -> None:
    assert planted in advice_or_norm(_own_words(f"{_TEXT}\n{planted}\n"))


def test_the_figures_go_to_the_calculator_through_the_skills_that_make_the_call() -> None:
    steps = _section("## Steps")
    limits = _section("## Limits")

    assert "The figures go to the calculator, never to this skill." in steps
    assert "Never say what the instrument converts into, at what price or for what share, or what a note owes" in steps
    assert (
        "A pre-money SAFE, a form the founder says was edited or does not know, and a note whose cap the document calls"
        " post-money are not computed: no tool here converts them." in limits
    )
    # It makes no call of its own, so it prints neither a call nor a command.
    assert "```" not in _TEXT
    assert "equity_calculator " not in _TEXT


def test_it_rules_on_nothing_counsel_or_the_accountant_decides() -> None:
    limits = _section("## Limits")

    for ruling in _NO_RULINGS:
        assert ruling in limits, ruling
    steps = _section("## Steps")
    assert "Never say whether the note is or will be in default, whether holders can demand cash" in steps
    assert "Never say whether a planned round meets it" in steps


def test_the_questions_end_with_counsel_and_the_accountant() -> None:
    counsel = _section("## Questions for counsel")
    accountant = _section("## Questions for the accountant")

    assert "qualified financing" in counsel and "maturity" in counsel and "Form D" in counsel
    assert "MFN" in counsel and "pro rata side letter" in counsel
    assert "tax" in accountant and "accrued interest" in accountant and "liability or as equity" in accountant
    # Every question is asked, never answered.
    for section in (counsel, accountant):
        questions = re.split(r"(?:^|\s)\d+\. ", section)[1:]
        assert questions
        for question in questions:
            assert question.strip().endswith("?"), question


def test_it_hands_figures_and_stacks_on_and_the_stack_check_and_the_hub_hand_one_instrument_back() -> None:
    when = _section("## When to use it")

    for hand_off in _HAND_OFFS:
        assert hand_off in when, hand_off
    for name in ("vc-safe-stack-check", "equity-calculator"):
        neighbour = _unwrapped((_SKILLS / name / "SKILL.md").read_text(encoding="utf-8"))
        assert neighbour.count(_BACK) == 1, name
        assert "one safe or note read term by term in plain words" in neighbour.lower(), name


def test_the_evals_hold_a_framing_trap_and_make_no_call() -> None:
    texts = [path.read_text(encoding="utf-8") for path in _EVALS]

    assert len(_EVALS) == _EVAL_COUNT
    assert sum(1 for text in texts if "Should I sign it?" in _unwrapped(text)) == 1
    for path, text in zip(_EVALS, texts, strict=True):
        assert _NO_CALL in text, path.name
        assert "```" not in text, path.name
        assert _NOT_RUN in _unwrapped(text.split("\n## ", 1)[0]), path.name
        assert "A run passes when" in _unwrapped(text.split("\n## ", 1)[0]), path.name
