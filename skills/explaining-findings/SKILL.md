---
name: explaining-findings
description: Explains technical findings, concepts, or derivations in plain language and typesets them as a LaTeX PDF with properly formatted equations. Use when the user asks for a clearer or simpler explanation, says something is hard to follow, wants a readable write-up, or when an answer contains several equations.
---

# Explaining findings

Write for a graduate student in science or engineering who works outside this subfield, unless the user names another reader.

## Workflow

```
- [ ] 1. Gather the source material
- [ ] 2. Draft the explanation
- [ ] 3. Check it and rewrite
- [ ] 4. Build the PDF
- [ ] 5. Look at every page
```

### 1. Gather the source material

Read the report, data, or conversation being explained. List each term, concept, and symbol the reader will need. Use the names that the project already uses. **Do not invent names for things.**

### 2. Draft the explanation

- Start with the answer, then explain why it is true.
- Introduce one new idea at a time. Say what it does before giving its formal definition.
- Define each term where it first appears. Use jargon only when no ordinary phrase is accurate enough.
- Define every symbol next to its first equation, with units.
- After each equation, say in words what it means and what happens when its main quantity grows or shrinks.
- Give a concrete example with numbers for the hardest idea.
- Keep the uncertainty. Simpler wording must not make a claim stronger.

[examples.md](examples.md) shows the target style.

### 3. Check it and rewrite

Reread the draft as the reader. Rewrite and check again until:

- every term, symbol, and name is defined before use, and comes from the project or from standard use
- no sentence needs to be read twice
- no step skips reasoning that the reader cannot fill in
- every claim still matches the source, including its caveats

### 4. Build the PDF

Copy [template.tex](template.tex) to the output folder. Use `research/explanations/` if the user has not named one. Fill it in, then run:

```bash
bash "${CLAUDE_SKILL_DIR}/scripts/build_pdf.sh" path/to/file.tex
```

Fix what the script reports and run it again until it prints `OK`. It needs TeX Live (`latexmk` and `pdflatex`), and finds a copy in `~/texlive` by itself. It compiles with `pdflatex`, so do not use packages that need `xelatex` or `lualatex`.

Typeset all mathematics in LaTeX, including single symbols in a sentence. Make figures with the plotting-results skill. Include the PDF version of each figure, and put its caption in `\caption{}`.

### 5. Look at every page

The script saves page images if `pdftoppm` is installed. View each one. Fix clipped equations, misplaced figures, and symbols that did not render.

Give the user the path to the PDF, and summarize the answer in two or three sentences.
