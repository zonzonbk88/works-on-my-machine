#!/usr/bin/env python3
"""Write the one-line entry for the 'it works on my machine' bounty.

Editor round kept the builder's line unchanged: the 2:14 a.m. timestamp
and the commented-out test are the specific confession the brief rewards,
"only" heightens the guilt, and the twist ("final fix") lands last.
Gate: exactly one line, at most 200 characters, no trailing newline.
"""
import os

LINE = 'It works on my machine; at 2:14 a.m. I commented out the only failing test and committed it as "final fix".'

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
