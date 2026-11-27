""" Render the audit to a standalone HTML report the reviewer can open. """

from __future__ import annotations

from pathlib import Path

from audit import TOLERANCE_VALUE, by_location, shrinkage_value, variances 

def render() -> str:
    rows = "\n".join(
        f".   <tr><td>{v.sku}</td><td>{v.location}</td><td>{v.counted}</td>"
        f"<td>{v.system}</td><td>{v.delta:+d}</td></tr>"
        for v in variances()
    )
    total = shrinkage_value()
    verdict = "PASS" if total <= TOLERANCE_VALUE else "FAIL"
    locations = "".join(f"<li>{k}: {v} units</li>" for k, v in by_location().items())
    return f"""<!doctype html>

<html><head><meta charset="utf-8"><title>Inventory audit</title></head>
<body>
    <h1>Invetory audit - {verdict}</h1>
    <p>Shrinkage value <strong>${total:,.2f}</strong> against a tolerance of 
       ${TOLERANCE_VALUE:,.2f}.</p>
    <table border="1" cellpadding="4">
        <tr><th>SKU</th><th>Location</th><th>Counted</th><th>System</th><th>Delta</th></tr>
{rows}
    </table>
    <h2>Units by location</h2>
    <ul>{locations}</ul>
</body></htmml>
"""

if __name__ == "__main__": 
    Path("audit-report.html").write_text(render(), encoding="utf-8")
    print(f"wrote audit-report.html ({len(render())}bytes)")
