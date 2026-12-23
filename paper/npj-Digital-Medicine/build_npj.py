#!/usr/bin/env python3
"""Build the npj Digital Medicine draft: derived numbers, format checks, PDF.

    python3 paper/npj-Digital-Medicine/emit_manuscript_numbers.py   # after any pipeline change
    python3 paper/npj-Digital-Medicine/build_npj.py [--no-pdf]

Steps: (1) emit_derived_numbers.py, emit_rq_numbers.py and emit_recheck_numbers.py (numbers_*.tex; each
stops if a sentence that compares numbers would become false); (2) checks the Article rules of the journal's content-types page (read
2026-12-16): title at most 15 words and free of punctuation, abstract at most 150 words (a macro
counts as one word), no subsections in the Introduction or Discussion, Methods last with a
Statistics and reproducibility subsection; (3) latexmk (pdflatex + BibTeX).
"""
from __future__ import annotations

import re
import subprocess
import sys
import os
from pathlib import Path

HERE = Path(__file__).resolve().parent
# TeX Live 2026; override with the TEX_BIN environment variable on another machine.
TEX_BIN = Path(os.environ.get("TEX_BIN", "/Volumes/samsung/texlive/2026/bin/universal-darwin"))


def words(tex: str) -> int:
    tex = re.sub(r"(?<!\\)%.*", "", tex)
    tex = re.sub(r"\\[A-Za-z]+\*?", "X", tex)          # a macro counts as one word
    tex = re.sub(r"[{}~]", " ", tex)
    return len(tex.split())


def macro_body(text: str, name: str) -> str:
    """Body of \\newcommand{\\name}{...}, found by brace matching."""
    start = text.find("\\newcommand{\\%s}{" % name)
    if start < 0:
        raise SystemExit(f"\\{name} not found in parts/01_title_abstract.tex")
    i = start + len("\\newcommand{\\%s}{" % name)
    depth, j = 1, i
    while depth:
        c = text[j]
        if c == "\\":
            j += 2
            continue
        depth += {"{": 1, "}": -1}.get(c, 0)
        j += 1
    return text[i:j - 1].lstrip("%\n")


def check_format() -> None:
    ta = (HERE / "parts" / "01_title_abstract.tex").read_text(encoding="utf-8")
    title = macro_body(ta, "paperTitle")
    n_title = len(title.split())
    print(f"title: {n_title} words")
    if n_title > 15:
        raise SystemExit("title exceeds 15 words")
    if re.search(r"[:;?!,.()\"']", title):
        raise SystemExit("title contains punctuation (npj: titles are free of punctuation)")
    n_abs = words(macro_body(ta, "paperAbstract"))
    print(f"abstract: {n_abs} words")
    if n_abs > 150:
        raise SystemExit("abstract exceeds 150 words")
    for part in ("02_introduction", "04_discussion"):
        t = re.sub(r"(?<!\\)%.*", "", (HERE / "parts" / f"{part}.tex").read_text(encoding="utf-8"))
        if re.search(r"\\(sub)+section\b", t):
            raise SystemExit(f"{part}: npj allows no subheadings here")
        if re.search(r"\\section\*?\{(Limitations|Conclusions?)\}", t):
            raise SystemExit(f"{part}: npj allows no limitations or conclusions section")
    meth = (HERE / "parts" / "05_methods.tex").read_text(encoding="utf-8")
    if "sec:methods-stats" not in meth:
        raise SystemExit("Methods: Statistics and reproducibility subsection (sec:methods-stats) missing")
    main = (HERE / "main.tex").read_text(encoding="utf-8")
    order = [main.index(r"\input{parts/%s}" % p) for p in ("02_introduction", "03_results", "04_discussion", "05_methods")]
    if order != sorted(order):
        raise SystemExit("main.tex: sections must run Introduction, Results, Discussion, Methods")
    for part in ("02_introduction", "03_results", "04_discussion", "05_methods"):
        print(f"{part}: {words((HERE / 'parts' / f'{part}.tex').read_text(encoding='utf-8'))} words (incl. tables)")


if __name__ == "__main__":
    subprocess.run([sys.executable, str(HERE / "emit_derived_numbers.py")], check=True)
    subprocess.run([sys.executable, str(HERE / "emit_rq_numbers.py")], check=True)
    subprocess.run([sys.executable, str(HERE / "emit_recheck_numbers.py")], check=True)
    check_format()
    if "--no-pdf" not in sys.argv:
        env = {"PATH": f"{TEX_BIN}:{os.environ.get('PATH', '/usr/bin:/bin')}", "TZ": "UTC"}
        r = subprocess.run(["latexmk", "-pdf", "-interaction=nonstopmode", "-halt-on-error", "main.tex"],
                           cwd=HERE, env=env)
        sys.exit(r.returncode)
