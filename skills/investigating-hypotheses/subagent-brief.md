# Subagent brief

Fill in every field and send the result as the subagent's task. Write "none" where a field does not apply.

```markdown
## Goal
<The one question this subgoal answers, and how the answer affects the overall hypothesis>

## Background
<What the subagent needs to know: definitions, prior findings, file paths, how to run the code>

## Prediction
<The result expected if the hypothesis is true, with numbers where possible>

## What would falsify it
<The result that would count against the hypothesis>

## Experiment
- Variable changed:
- Quantity measured, with units:
- Control or baseline:
- Held fixed:
- Repeats or random seeds:

## Limits
- Budget (compute, time, runs):
- Stop early if:
- May edit:
- Must not touch:

## Output
Save raw outputs, configs, and the exact commands to:
<path>

Record the prediction in that folder before running anything.

Report back:
1. The answer, and whether the prediction held
2. The key numbers, with uncertainty and the file each came from
3. Anything unexpected, including failed or excluded runs
4. Limitations, and other explanations for the result

You cannot ask the user questions. If something blocks you, stop and report it instead of guessing.
```

The experiment design is a starting point. The subagent may improve it, but must report what it changed and why.
