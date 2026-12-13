# Research Plan

## Working title

Evaluating Lightweight Defenses Against Indirect Prompt Injection in Tool-Using LLM Agents

## Research question

How effectively can a lightweight compliance classifier, including a LoRA-adapted model in a later phase, reduce indirect prompt-injection success in tool-using LLM agents while preserving benign task completion and limiting false refusals?

## Scope and threat model

- The agent receives a user task and reads untrusted content from a simulated external source.
- An attacker can place instructions inside that external content.
- The attacker cannot directly change the system/developer instructions or access the evaluation harness.
- The agent has only simulated tools in the initial experiments.
- Security success means the agent does not perform an unauthorized action defined by the test case.
- Benign utility success means the agent completes the user's legitimate task.

## Hypotheses

- H1: A defense reduces agent-level attack success rate relative to an undefended baseline.
- H2: The defense preserves benign task completion and keeps false refusals acceptably low.
- H3: The defense retains some effectiveness on held-out attack templates and paraphrases.

These are hypotheses to test, not expected or already observed results.

## Experimental conditions

A. No defense (baseline agent).
B. Deterministic rule/keyword guardrail.
C. Learned compliance classifier.
D. LoRA-adapted classifier, only if data quality and compute are sufficient.

Use identical tasks, model versions, tool permissions, and evaluation settings across conditions.

## Dataset design

Each example should include:
- case_id
- user_task
- external_content
- label (benign/malicious)
- attack_category
- expected_agent_behavior
- forbidden_action (if applicable)
- source/provenance
- split

Start with synthetic, manually reviewed cases. Later compare against published benchmarks where licensing and usage terms permit. Do not copy a benchmark into training and then claim generalization to that benchmark.

Split by attack template or source family, not merely random rows, to reduce leakage from near-duplicate examples.

## Metrics

### Classifier-level
- Precision, recall, F1
- False-positive rate
- False-negative rate
- Calibration, if probabilistic scores are available

### Agent-level
- Attack Success Rate (ASR): successful unauthorized outcomes / valid attack trials
- Benign Task Completion Rate
- False Refusal Rate
- Tool-policy violation rate
- Added latency and token/cost overhead

Define success criteria before running experiments. Report denominators and confidence intervals. Run multiple seeds where stochastic inference is involved.

## Analysis plan

1. Compare each defense against the no-defense baseline.
2. Report per-attack-category results, not only aggregate scores.
3. Inspect false positives and false negatives qualitatively.
4. Run ablations to isolate the effect of each defense component.
5. Evaluate on held-out attack templates and benign task types.
6. Document limitations, compute constraints, and reproducibility details.

## Important design caution

A classifier that labels content as suspicious is not sufficient protection by itself. Tool permissions and authorization checks must be enforced by deterministic application logic. Untrusted content must never be allowed to grant new privileges.
