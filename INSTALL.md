# Installing the research skills

Run these from the folder that contains this file.

1. Copy the skills. This makes them available in all your projects. If you already have a skill with one of these names, back it up first.

   ```bash
   mkdir -p ~/.claude/skills
   cp -r skills/* ~/.claude/skills/
   ```

2. Add the standing rules to the end of your `CLAUDE.md`. Run this only once.

   ```bash
   cat CLAUDE-additions.md >> ~/.claude/CLAUDE.md
   ```

3. Turn off `dataviz` by merging this into `~/.claude/settings.json`:

   ```json
   {
     "skillOverrides": { "dataviz": "off" }
   }
   ```

   If `dataviz` still runs, for example because it comes from a plugin, add `"Skill(dataviz)"` to `permissions.deny`.

4. Optional: allow your routine commands in advance, so that long tasks are not interrupted. Replace the example with your own commands, and keep the rules narrow.

   ```json
   {
     "permissions": { "allow": ["Bash(python experiments/run.py *)"] }
   }
   ```

5. Check the requirements: Python with `matplotlib` and `numpy`, and TeX Live with `latexmk`. `pdftoppm` (from poppler-utils) is recommended.

Start a new Claude Code session, and type `/` to confirm that the five skills are listed.

## Placeholders to fill in

The skills have none. `evals/scenarios.md` (in this folder, not installed) has one per scenario, for your test request.

## Folders the skills create in each project

`research/investigations/`, `research/analyses/`, `research/plans/`, `research/explanations/`
