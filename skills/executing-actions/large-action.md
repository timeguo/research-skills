# Large action

```
- [ ] 1. Find the supporting evidence
- [ ] 2. Write the detailed plan
- [ ] 3. Get it approved
- [ ] 4. Set up the rollback point and run the commands that need permission
- [ ] 5. Work through the milestones, checking each one
- [ ] 6. Verify the whole result
```

## 1. Find the supporting evidence

A large action must rest on preliminary results. Look in `research/investigations/` for a report that supports the approach, and check that:

- the verdict is "supported"
- its conditions match this action (data, scale, code version)
- its limitations do not undermine the plan

If there is no suitable report, or it is inconclusive or refuted, stop and ask the user to choose:

1. Point to evidence kept elsewhere.
2. Run an investigation first, with the investigating-hypotheses skill.
3. Go ahead without evidence. Record this in the plan as a risk.

## 2. Write the detailed plan

Save it to `research/plans/YYYY-MM-DD-<short-name>.md`, so that it survives a long session.

```markdown
# <Action>

## Intent
<What the user wants, and what counts as finished>

## Evidence
<Report path, and the finding this plan relies on>

## Out of scope
<What will not change>

## Design
<Main decisions, with the reason and the rejected alternative for each>

## Milestones
| # | Result | Files affected | Check that proves it works |
|---|---|---|---|

## Assumptions
<Every trivial assumption, one line each>

## Needs permission
<Every command, grouped by milestone>

## Risks and rollback
<What could go wrong, how it would be noticed, how to undo it>
```

Each milestone must leave the project in a working state. Put the riskiest milestone as early as possible.

## 3. Get it approved

Show the user the intent, main design decisions, milestones, assumptions, and permissions. Wait for approval.

## 4. Set up

Create a branch or worktree as the rollback point. Record the state of the existing tests before changing anything. Then run the commands that need permission first.

## 5. Work through the milestones

For each milestone: implement it, run its check, fix and rerun until it passes, then update the plan file. Do not start the next milestone while a check is failing.

Pause and ask the user if a check still fails after three different attempts, the design has to change, or the evidence turns out not to apply.

## 6. Verify the whole result

Run the full test suite and compare it with the state recorded in step 4. Check the result against the intent, one point at a time. Report what was built, the results of the checks, differences from the plan, and known limitations.
