---
name: investigating-hypotheses
description: Plans and runs new experiments to test a hypothesis or judge whether an idea is feasible, using one subagent per subgoal and ending in an evidence-based verdict. Use when the user asks to investigate, test, probe, or find out whether something is true, works, or is feasible. Not for interpreting results that already exist (analyzing-results) or for starting an optimization run or a new project (executing-actions).
---

# Investigating hypotheses

Reach a verdict on a hypothesis through experiments that could have proved it wrong.

Only the main session can ask the user questions. Subagents cannot.

## Workflow

Copy this checklist and tick items off:

```
- [ ] 1. Frame the question
- [ ] 2. Break it into subgoals
- [ ] 3. Get the plan approved
- [ ] 4. Run one subagent per subgoal
- [ ] 5. Check the evidence
- [ ] 6. Combine into a verdict
- [ ] 7. Save the report and present it
```

### 1. Frame the question

Read the relevant code, data, and earlier reports in `research/investigations/`. Then write down:

- **Hypothesis**: one falsifiable sentence. For a feasibility question, state the threshold that counts as feasible.
- **Decision**: what the user will do differently depending on the answer.
- **Budget**: the limit on compute, time, and number of runs.

Ask the user about anything missing that would change the experiments.

### 2. Break it into subgoals

Each subgoal answers one question that the verdict depends on. Mark which subgoals are independent and which must wait for another. Put the subgoal most likely to sink the hypothesis first, so that a failure saves the rest of the budget.

### 3. Get the plan approved

Show the hypothesis, the subgoals, the experiment for each, and the estimated cost. Wait for approval before running anything expensive.

### 4. Run one subagent per subgoal

Fill in [subagent-brief.md](subagent-brief.md) for each subagent. A subagent cannot see this conversation, so the brief must stand on its own.

- Run independent subgoals in parallel, unless they compete for the same GPU, files, or ports.
- Use subagents by default. Use an agent team only if it is enabled and its members must exchange findings while they work.

### 5. Check the evidence

Before accepting a subagent's findings, open its raw outputs and confirm that:

- the reported numbers match the logs or data files
- the control or baseline ran under the same conditions
- the prediction was written before the run, and was not adjusted afterwards
- failed and excluded runs are reported

If a check fails, send the subagent back with the specific problem. Stop when the evidence passes or the budget is spent.

### 6. Combine into a verdict

Choose one: **supported**, **refuted**, or **inconclusive**. If subgoals disagree, say so and explain what would settle it.

### 7. Save the report and present it

Save the report to `research/investigations/YYYY-MM-DD-<short-name>.md` using [report-template.md](report-template.md). executing-actions looks there for evidence, so do not save it elsewhere.

Make figures with the plotting-results skill. Give the user the verdict first, in plain language. If the explanation needs many equations, use the explaining-findings skill to produce a PDF.
