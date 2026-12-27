---
name: executing-actions
description: Carries out a user request exactly as intended by resolving ambiguities, typos, and contradictions first, then planning, executing, and verifying. Use when the user wants to start an optimization run with modified parameters or start a new project. Not for open questions that need experiments (investigating-hypotheses).
---

# Executing actions

Do what the user meant, and prove that it was done.

## 1. Choose the size

The action is **large** if any of these is true. Otherwise it is **small**.

- It creates a new project or forks a codebase.
- It changes an interface, data format, or architecture that other code depends on.
- It is hard to undo.
- It needs several stages that must each work before the next.

If it is unclear, ask the user.

## 2. Clarify the intent

First read the relevant code and files, so that you do not ask what you can find out yourself. Then check the request for:

- **Typos**: names, paths, numbers, or units that do not match the project
- **Contradictions**: parts that cannot both be true, or that conflict with the code
- **Vague terms**: "clean up", "faster", "the usual settings"
- **Missing limits**: what must not change, and what counts as finished

Sort every open point into one of two groups:

- **Result-changing**: a different answer would lead to a different result. Ask the user.
- **Trivial**: every reasonable answer leads to the same result, or the choice is easily reversed. Do not ask. List it in the plan as an assumption.

If you are unsure which group a point belongs to, treat it as result-changing.

When asking:

- Ask every result-changing question, the most important first.
- Give concrete options, and say what each one leads to.
- Quote the unclear part. For a suspected typo, state your reading: "You wrote X, which does not exist. Did you mean Y?"
- If an answer raises a new result-changing question, ask it before planning.

Example of sorting:

> Request: "Rerun the sweep with lr 0.1 to 0.001 and save the plots."
>
> - Result-changing: How many values, and are they spaced logarithmically? Should the old results be overwritten?
> - Trivial: Plots go in the existing `figures/` folder, as PDF and PNG.

## 3. Follow the workflow for that size

- Small action: read [small-action.md](small-action.md)
- Large action: read [large-action.md](large-action.md)

## Approvals

Aim to have every permission prompt appear while the user is still present.

1. In the plan, list each command that may need permission: installs, downloads, deletions, network access, job submission, and writes outside the project.
2. Approving the plan does not grant these permissions. Offer the exact permission rules that the user could add to their settings.
3. After the plan is approved, run the commands that need permission first, wherever the order allows.
4. Never work around a denied permission. Report it and ask.

If you discover during the work that the plan is wrong, or that a trivial assumption matters after all, stop and ask before continuing.
