import re
from pathlib import Path

D = Path(".")
OUT = D / "paper/main.tex"


def read(p):
    return (D / p).read_text(encoding="utf-8")


def strip_comments(t):
    """Drop whole-line % comments but keep escaped \\% inside text."""
    return "\n".join(l for l in t.split("\n")
                     if not l.lstrip().startswith("%"))


def between(t, start, end=None):
    a = t.index(start)
    b = t.index(end, a) if end else len(t)
    return t[a:b].rstrip()


fm = read("paper/front_matter.tex")
abstract = between(fm, r"\begin{abstract}", r"\end{abstract}") + "\n\\end{abstract}"
keywords = between(fm, r"\vspace{0.5em}", "% IEEE template:").rstrip()
ai_stmt = strip_comments(between(fm, r"\section*{Statement on AI Assistance}"))

sections = strip_comments(between(read("paper_draft_sections.tex"),
                                  r"\section{Introduction}"))
body = strip_comments(between(read("paper/paper_body.tex"),
                              r"\section{Methodology}"))

PREAMBLE = r"""% =====================================================================
