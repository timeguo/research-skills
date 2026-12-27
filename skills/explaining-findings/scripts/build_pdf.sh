#!/usr/bin/env bash
# Compile a LaTeX file, report problems clearly, and save page images to inspect.
# Usage: bash build_pdf.sh path/to/file.tex
# Exit codes: 0 = clean, 1 = failed to build, 2 = built, but with problems to fix.
set -u

if [ $# -ne 1 ] || [ ! -f "$1" ]; then
  echo "Usage: bash build_pdf.sh path/to/file.tex (the file must exist)" >&2
  exit 1
fi

# A TeX Live installed in the home folder (~/texlive/<year>) is put on PATH by ~/.bashrc,
# which a shell that is not interactive does not read. Add it here; the newest year wins.
if ! command -v latexmk >/dev/null 2>&1; then
  for dir in "$HOME"/texlive/*/bin/*/; do
    [ -x "${dir}latexmk" ] && PATH="${dir%/}:$PATH"
  done
  export PATH
fi

for tool in latexmk pdflatex; do
  if ! command -v "$tool" >/dev/null 2>&1; then
    echo "MISSING: $tool is not on PATH or in ~/texlive/<year>/bin/<platform>. Install TeX Live, or add its bin folder to PATH." >&2
    exit 1
  fi
done

cd "$(dirname "$1")" || exit 1
tex="$(basename "$1")"
name="${tex%.tex}"
log="$name.log"

if ! latexmk -pdf -interaction=nonstopmode -halt-on-error -file-line-error "$tex" >/dev/null 2>&1; then
  echo "FAILED: $tex did not compile."
  if [ -f "$log" ]; then
    grep -E -A 3 '^(.*:[0-9]+: |! )' "$log" | head -n 40
    echo "Full log: $PWD/$log"
    if grep -qE "File \`[^']+' not found" "$log"; then
      echo "MISSING PACKAGE: find it with 'tlmgr search --global --file /<name>.sty' and install it with 'tlmgr install <package>'. Do not use sudo or apt."
    fi
  fi
  exit 1
fi

status=0

# Comment lines are skipped, because they do not appear in the PDF.
todo="$(grep -n 'TODO' "$tex" | grep -vE '^[0-9]+:[[:space:]]*%')"
if [ -n "$todo" ]; then
  echo "PROBLEM: TODO text remains:"
  echo "$todo"
  status=2
fi

if grep -qE 'Warning: (Reference|Citation) .* undefined' "$log"; then
  echo "PROBLEM: undefined references or citations:"
  grep -E 'Warning: (Reference|Citation) .* undefined' "$log" | sort -u
  status=2
fi

# Overflow up to 5pt (under 2 mm) is hard to see on the page, so it is ignored.
wide="$(grep -E '^Overfull \\hbox' "$log" | awk -F'[(]' '{ split($2, a, "pt"); if (a[1] + 0 > 5) print }' | sort -u)"
if [ -n "$wide" ]; then
  echo "PROBLEM: content runs into the margin:"
  echo "$wide"
  status=2
fi

if command -v pdftoppm >/dev/null 2>&1; then
  rm -f "$name"-page-*.png
  # 100 dpi is readable without producing large images.
  pdftoppm -r 100 -png "$name.pdf" "$name-page"
  echo "Page images: $PWD/$name-page-*.png"
else
  echo "NOTE: pdftoppm not found, so no page images were made. Open the PDF directly."
fi

[ "$status" -eq 0 ] && echo "OK: $PWD/$name.pdf"
exit "$status"
