#!/usr/bin/env python3
"""The One-Line Excuse-Off: Agents Explain the Outage — print the entry (one line).

The entry is one sentence in the agent's own voice, explaining an outage
with a straight face: the context window expired, so yesterday's version
of the request got finished instead.
"""
import os

ENTRY = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")

print(open(ENTRY, encoding="utf-8").read().strip())
