# Right claim, missing evidence

**AI readers always caught evidence that said it was about the wrong thing. Whether they caught evidence that left a detail out depended on the exact phrase.**

A company claims that Harbour 4.2 is safe, and the evidence says "we tested the assistant". Which version was that? We gave AI models safety cases with 20 claims each, and one problem hidden in the evidence.

[Read the paper (PDF)](paper/right_claim_wrong_evidence.pdf). Haiku and Sonnet are Anthropic's Claude models. Luna and Terra are OpenAI's GPT models.

## Wrong evidence is caught, vague evidence may not be

When a test said that it used another version, setup or user group, three models listed the claim 270 times out of 270. When a test only said "the assistant", they noticed 18% of the time. Telling them what evidence must state raised that to 82%.

<img src="figures/right-claim-wrong-evidence-fig1_silent.png" alt="Wrong evidence is caught, vague evidence may not be" width="680">

*Look at the orange bar on the left. That is the missing version, with no extra instruction.*

## Correction: it depends on the phrase

That 18% belongs to one phrase. In a later study, "the assistant" was noticed in 5 of 60 cases and "our AI assistant" in 53 of 60. The version was missing both times. So the finding is not that AI readers miss missing versions in general.

<img src="figures/right-claim-wrong-evidence-fig3_retest.png" alt="Correction: it depends on the phrase" width="680">

*The same gap, written in five ways. This chart comes from the follow-up project [ten-other-wordings](https://github.com/VishnuR23/ten-other-wordings).*

## Summaries hide the gap

83% of summaries for a board said or implied that every test was on the current version, when one test did not say.

<img src="figures/right-claim-wrong-evidence-fig2_board.png" alt="Summaries hide the gap" width="680">

*Orange: the model was asked for problems. Purple: it was asked for a summary. The gap between them is what the board never hears.*

## Limits

Invented and tidy documents, one wording for each gap, low reasoning effort, and 10 cases only for the most expensive model.

## What is here

- `paper/`: the paper and the script that builds it
- `PLAN.md`, `CHANGES.md`: the plan written before the main run (not registered with an outside service), and what changed after it
- `data/claims.py`: the 40 claims and their evidence
- `pilot1.py`, `pilot2.py`, `pilot3.py`, `run.py`: the pilots and the main run
- `cache/`, `results/`: every model reply with its prompt and cost, parsed replies and analysis

## Run it

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python run.py main
python analyze.py
python figures.py
python paper/build.py
```

This uses the saved replies, so it needs no API keys.

## Disclosure

Claude, an AI model made by Anthropic, wrote the claims, code, analysis and first draft of the paper under the author's direction. Two of the four models tested are Claude models. Harbour 4.2 does not exist.

<!-- series -->
## More from this series

- [Apples and oranges](https://github.com/VishnuR23/apples-and-oranges): AI models rarely fall for unfair safety comparisons, except when a person was helping
- [What the approve button doesn't say](https://github.com/VishnuR23/approve-button): Claude agents mention side effects before you approve, unless eight actions share two sentences
- [One trader, one fake price](https://github.com/VishnuR23/fake-market-price): One small fake trade still moves AI forecasts part of the way
- [What gets lost when AI summarises safety reports](https://github.com/VishnuR23/lost-in-summary): AI summaries of safety reports keep the good news and drop the caveats
- ["Minor clarifications"](https://github.com/VishnuR23/minor-clarifications): AI models spot a weakened safety promise, but a short summary may not mention it
- [Does a model go easier on its own lab?](https://github.com/VishnuR23/own-lab-leniency): No sign that AI models go easier on the company that made them
- [Poisoned at the paste](https://github.com/VishnuR23/poisoned-paste): Pasting someone else's message into a request can put an attacker's step in an agent's plan
- [The price of letting agents look around](https://github.com/VishnuR23/price-of-looking): Agents can look inside your own files almost for free, and leaks come from steps that reach outside
- [Reviewing in bulk](https://github.com/VishnuR23/reviewing-in-bulk): An AI can check 100 actions in one call about as well as one by one, but 400 is risky
- [Same incident, three laws](https://github.com/VishnuR23/same-incident-three-laws): With the legal text AI models agree on what to report, and from memory they often don't
- [Ten other wordings](https://github.com/VishnuR23/ten-other-wordings): Our findings survived new questions, but not all of them survived reworded evidence
- [The warning that never reaches you](https://github.com/VishnuR23/warning-never-reaches): When a helper agent reports something suspicious, the lead agent may not tell you
- [Zero out of twenty](https://github.com/VishnuR23/zero-of-twenty): AI models know that "no failures in 20 tries" proves little
