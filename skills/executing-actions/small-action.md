# Small action

```
- [ ] 1. Compare the settings, if the action starts a run
- [ ] 2. Write the plan
- [ ] 3. Get it approved
- [ ] 4. Run the commands that need permission first
- [ ] 5. Carry out the plan
- [ ] 6. Verify against the intent
```

## Comparing the settings

Do this when the action starts a run, such as an optimization, a simulation, or a training run. The table lets the user catch a wrong setting before the run starts, and reminds them of the settings they did not change.

1. Choose the reference run: the one the user names, otherwise the most recent comparable run. Read its settings from its saved config or log, not from memory. If no run is recorded, use the defaults in the code and say so.
2. Find the value this run will really use for every setting that affects the result or where the output is saved. Follow the code through command-line flags, config files, defaults and constants in the code, and environment variables.
3. Fill in the table, with units. Sort the rows by the last column, in the order shown.

```markdown
Reference: <the run, and the file its settings were read from>

| Setting | Reference | This run | Set in | Change |
|---|---|---|---|---|
| <name> | <value> | <value> | <flag, or file and line> | requested / NOT requested / same |
```

- **NOT requested** means the value differs from the reference although the user did not ask for it. Treat each one as a result-changing question, and ask before writing the plan.
- List every **same** row too. Do not shorten the table.
- If the reference has no record of a setting, write "not recorded".

## Plan format

Keep it to about half a page, not counting the settings table.

```markdown
**Intent**: <one sentence, in the user's terms>
**Settings**: <the comparison table, or "not a run">
**Steps**: <numbered; name the files and commands>
**Assumptions**: <every trivial assumption, one line each>
**Needs permission**: <commands, or "none">
**Finished when**: <a check that can be run or observed>
```

Show the plan and wait for approval. The user can correct any assumption in the same reply.

## Carrying it out

Do only what the plan says. If you notice a related problem, report it at the end instead of fixing it.

## Verifying

For a run, check its first log lines or saved config as soon as it starts, and confirm that every setting matches the approved table. If one does not, stop the run and report it.

Run the "Finished when" check. If it fails, fix the cause and run it again. If the fix goes beyond the plan, ask first.

Report what changed, the result of the check, and anything that differs from the plan.
