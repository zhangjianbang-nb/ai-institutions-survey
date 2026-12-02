#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Add stable chapter anchors (ch-0..ch-N) to the report HTML.

Idempotent: skips files that already carry id="ch-0".
Usage: python3 scripts/add_survey_anchors.py site/survey.html publish/survey.html
"""
import re, sys

for path in sys.argv[1:]:
    h = open(path, encoding="utf-8").read()
    if 'id="ch-0"' in h:
        print("skip  %s (already anchored)" % path)
        continue
    n = [0]

    def rep(_m):
        i = n[0]
        n[0] += 1
        return '<h2 id="ch-%d">' % i

    h = re.sub(r"<h2>", rep, h)
    open(path, "w", encoding="utf-8").write(h)
    print("done  %s (%d anchors)" % (path, n[0]))
