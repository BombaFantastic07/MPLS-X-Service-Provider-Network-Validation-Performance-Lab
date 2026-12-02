import json

def markdown(results, evidence="LIVE EXECUTION"):
    passed = sum(r["status"] == "PASS" for r in results)
    failed = sum(r["status"] == "FAIL" for r in results)
    errors = sum(r["status"] == "ERROR" for r in results)
    lines = [
        "# MPLS-X Test Report", "",
        f"**Evidence classification: {evidence}**", "",
        f"- Total: {len(results)}",
        f"- Passed: {passed}",
        f"- Failed: {failed}",
        f"- Errors: {errors}", "",
        "| Test | Status | Duration (ms) | Details |",
        "|---|---:|---:|---|"
    ]
    for r in results:
        details = json.dumps(r["details"]).replace("|", "\\|")
        lines.append(f"| {r['test']} | **{r['status']}** | {r['duration_ms']} | `{details}` |")
    lines += ["", "> Host-side checks are not a substitute for PE/P control-plane verification.",
              "> A passing ping does not prove MPLS label correctness or VPN route isolation."]
    return "\n".join(lines) + "\n"

def save_reports(results, out, stem):
    out.mkdir(parents=True, exist_ok=True)
    jp, mp = out / f"{stem}.json", out / f"{stem}.md"
    jp.write_text(json.dumps(results, indent=2), encoding="utf-8")
    mp.write_text(markdown(results), encoding="utf-8")
    return jp, mp
