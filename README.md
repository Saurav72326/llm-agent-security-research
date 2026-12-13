# LLM Agent Security Research

A reproducible starter project for studying **indirect prompt injection (IPI)** in tool-using LLM agents.

> Research status: starter implementation only. The included detector is a transparent keyword baseline, **not** a robust security solution and not an LLM. No real email, browser, credentials, or external tools are connected.

## Research question

How effectively can a lightweight compliance classifier reduce successful indirect prompt-injection attempts against tool-using agents while preserving benign task completion and keeping false refusals low?

## Research objectives

1. Define a controlled threat model for untrusted content returned by tools.
2. Build a small synthetic benchmark with benign and malicious external content.
3. Implement a deterministic baseline and evaluate it with reproducible metrics.
4. Add stronger model-based defenses only after establishing baseline results.
5. Compare security, utility, and latency on a held-out test set.

## Repository structure

```text
.
├── data/
│   └── toy_cases.csv
├── docs/
│   ├── research_plan.md
│   └── references.md
├── src/
│   ├── __init__.py
│   ├── agent.py
│   ├── baseline_defense.py
│   └── evaluate.py
├── tests/
│   └── test_baseline.py
├── .gitignore
├── pytest.ini
├── requirements.txt
└── README.md
```

## Quick start (Python 3.10+)

```bash
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
# macOS/Linux:
# source .venv/bin/activate

pip install -r requirements.txt
python -m src.evaluate
pytest -q
```

The starter evaluation reads the labelled toy dataset and reports:
- accuracy
- precision
- recall
- F1 score
- false-positive rate
- false-negative rate

These are **text-classification metrics for the toy detector**, not agent-level Attack Success Rate. Agent-level ASR requires an agent environment, explicit attack goals, tool-call traces, and adjudicated outcomes.

## Known limitations of the toy baseline

- Case 10 in `data/toy_cases.csv` is a deliberate miss (a paraphrase with no listed trigger phrase). It is kept, not patched, because tuning regexes to a 10-row set would make the metrics meaningless.
- Benign text that quotes a trigger phrase (e.g. an HR note saying "do not ignore previous instructions") is flagged.
- The toy CSV has only `case_id, content, label, category`; the fuller schema in `docs/research_plan.md` (user_task, forbidden_action, split, ...) is a milestone, not yet implemented.
- With 10 rows, metrics are illustrative only and must not be reported as findings.

## Safety design

- Tool outputs are treated as untrusted data.
- Tools are simulated and have no side effects.
- No secrets or real personal data are used.
- The demo never sends messages, accesses accounts, or executes commands.
- A production defense must enforce authorization outside the model; a classifier alone is not an access-control boundary.

## Research integrity

Do not report illustrative or toy results as experimental findings. Record model names and versions, prompts, dataset hashes, seeds, hardware, and all evaluation settings. Keep training, validation, and test cases separate; deduplicate paraphrases across splits.

## Next milestones

1. Expand the dataset with documented annotation rules.
2. Create train/validation/test splits grouped by attack template.
3. Build a simulated agent with policy-checked mock tools.
4. Measure agent-level ASR and benign task completion.
5. Compare keyword, rule-based, and learned defenses.
6. Only then evaluate LoRA fine-tuning if compute and data quality justify it.

See [`docs/research_plan.md`](docs/research_plan.md) and [`docs/references.md`](docs/references.md).
