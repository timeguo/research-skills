---
name: analyzing-results
description: Interprets existing experimental results using theory, separating facts, inferences, and suggestions. Use when the user asks to analyze, interpret, or explain why results, data, logs, or measurements look the way they do. Not for running new experiments (investigating-hypotheses).
---

# Analyzing results

Explain a set of results using theory whose sources have been checked.

Only the main session can ask the user questions. Subagents cannot.

## Workflow

Copy this checklist and tick items off:

```
- [ ] 1. Take stock of the results
- [ ] 2. Theory review (one subagent)
- [ ] 3. User reviews the theory: STOP and wait
- [ ] 4. Analysis (one subagent per theoretical direction)
- [ ] 5. Combine the conclusions
- [ ] 6. Make the figures
- [ ] 7. Explain the findings (one subagent)
```

### 1. Take stock of the results

Read the data itself, not only its summary. List what was measured, under which conditions, with what uncertainty, and what is missing. Confirm with the user which question the analysis should answer, if it is unclear.

### 2. Theory review

Start one subagent. Give it the list from step 1 and [theory-review-template.md](theory-review-template.md). It finds the theory the analysis rests on, locates references, and marks every claim as verified or unverified.

A claim counts as verified only if the subagent opened a source that supports it, not if it was recalled from memory.

### 3. User reviews the theory

Show the user the summary, the unverified claims, and the references that are needed. Then stop. **Do not start the analysis until the user approves.**

If the user supplies material, have the theory subagent read it and update the review. Show what changed. Repeat until the user approves.

### 4. Analysis by theoretical direction

Choose directions that could give different explanations of the results. Two to four is typical. Start one subagent for each, and give each one:

- the approved theory review
- the paths to the results
- its theoretical direction, and the question to answer
- the instruction to report in full technical detail, including derivations, assumptions, and where its explanation fails

Tell each subagent to label each statement as one of:

- **Fact**: directly visible in the data, with the file or figure it comes from
- **Inference**: follows from facts plus theory, with the reasoning and the source
- **Suggestion**: a proposed next step, with what it would settle

### 5. Combine the conclusions

Check the key numbers against the data. Compare the directions: where they agree, where they conflict, and which evidence would separate them. Do not hide a conflict by averaging it into one story. Write the technical report with [report-template.md](report-template.md) and save it to `research/analyses/YYYY-MM-DD-<short-name>.md`.

### 6. Make the figures

Use the plotting-results skill. Figures come before the explanation because the PDF includes them.

### 7. Explain the findings

Start one last subagent. Tell it to use the explaining-findings skill, and give it the path to the technical report and the figures. It must not add claims that are not in the report.

Compare its PDF with the technical report before presenting it. Give the user the PDF, the technical report, and a short summary.
