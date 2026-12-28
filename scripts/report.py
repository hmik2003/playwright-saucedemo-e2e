"""Builds the start page of the report and the README badge from the results of every browser.

Usage: python scripts/report.py site
"""

import json
import sys
from pathlib import Path
from xml.etree import ElementTree

site = Path(sys.argv[1])
rows, passed_all, failed_all, known_all = [], 0, 0, 0
for file in sorted(site.glob("*.xml")):
    suite = ElementTree.parse(file).getroot().find("testsuite")
    failed = int(suite.get("failures")) + int(suite.get("errors"))
    known = int(suite.get("skipped"))  # pytest counts known bugs (xfail) as skipped in this file
    passed = int(suite.get("tests")) - failed - known
    passed_all, failed_all, known_all = passed_all + passed, failed_all + failed, known_all + known
    name = file.stem.capitalize()
    rows.append(
        f'<tr><th><a href="{file.stem}.html">{name}</a></th><td>{passed}</td><td>{failed}</td><td>{known}</td></tr>'
    )

message = f"{passed_all} of {passed_all + failed_all} passed, {known_all} known bug checks"
badge = {"schemaVersion": 1, "label": "tests", "message": message, "color": "red" if failed_all else "brightgreen"}
(site / "badge.json").write_text(json.dumps(badge), encoding="utf-8")
(site / "index.html").write_text(
    f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>SauceDemo tests: {message}</title>
<style>
  body {{ max-width: 40rem; margin: 4rem auto; padding: 0 1.25rem; font: 1.1rem/1.6 system-ui, sans-serif; color: #1f2937; }}
  table {{ width: 100%; border-collapse: collapse; }}
  th, td {{ padding: 0.7rem 0.4rem; border-bottom: 1px solid #cbd5e1; text-align: left; }}
  a {{ color: #14532d; }}
</style>
</head>
<body>
<h1>SauceDemo tests</h1>
<p>{message}. From the latest run on the main branch.</p>
<table>
<thead><tr><th>Browser</th><th>Passed</th><th>Failed</th><th>Known bugs</th></tr></thead>
<tbody>{"".join(rows)}</tbody>
</table>
<p><a href="https://github.com/hmik2003/playwright-saucedemo-e2e">Code on GitHub</a></p>
</body>
</html>
""",
    encoding="utf-8",
)
print(message)
