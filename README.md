# Right claim, missing evidence

A safety case lists claims about a system and gives evidence for each. This project tests whether AI readers notice when the evidence does not match the claim, and when it leaves out a detail that the claim depends on.

**Paper:** [paper/right_claim_wrong_evidence.pdf](paper/right_claim_wrong_evidence.pdf)

![Main result](figures/right-claim-wrong-evidence-fig1_silent.png)

- **Wrong evidence is caught.** When a test said that it used another version, setup or user group, three models listed the claim 270 times out of 270.
- **A missing version is not.** When a test only said "the assistant", they noticed in 18% of cases. Missing setups and users were noticed in 96%.
- **Correction, 28 December 2026.** That 18% belongs to one phrase. In a [later study](https://github.com/VishnuR23/ten-other-wordings), "the assistant" was caught in 5 of 60 cases and "our AI assistant" in 53 of 60. The version was missing both times.
- **One sentence helps.** Saying what evidence must state raised 18% to 82%.
- **Summaries hide the gap.** 83% of board summaries said or implied that every test was on the current version, when one test did not say.

Limits: invented and tidy documents, one wording for each gap, low reasoning effort, and 10 cases only for the most expensive model.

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
