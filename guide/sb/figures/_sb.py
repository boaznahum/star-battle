"""Path setup for the guide tools. Every script starts with `import _sb`.

Puts guide/sb and its subfolders on sys.path, so a script in any subfolder can import
engine_k, render_k, mode2, a figure helper or a board file. Gives the folders as constants:
  _sb.SB    guide/sb (the old /home/claude/sb)
  _sb.DATA  guide/sb/data (boards, marks, pickles)
  _sb.OUT   guide/sb/out (generated pictures; not in git)
A copy of this file sits in each subfolder, so `import _sb` works whichever folder a script runs from.
"""
import os
import sys

_here = os.path.dirname(os.path.abspath(__file__))
SB = _here if os.path.exists(os.path.join(_here, 'engine_k.py')) else os.path.dirname(_here)
DATA = os.path.join(SB, 'data')
OUT = os.path.join(SB, 'out')
SUBDIRS = ('coach', 'tests', 'puzzles', 'figures')

for _d in SUBDIRS + ('',):
    _p = os.path.join(SB, _d) if _d else SB
    if _p not in sys.path:
        sys.path.insert(0, _p)
os.makedirs(OUT, exist_ok=True)
