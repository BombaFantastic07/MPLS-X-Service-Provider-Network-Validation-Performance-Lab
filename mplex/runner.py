import json
import re
import shutil
import subprocess
import time

def result(test, status, details, duration_ms=0):
    return {"test": test, "status": status, "details": details,
            "duration_ms": round(float(duration_ms), 2)}

def ping(test, host, count=3):
    start = time.perf_counter()
    if not shutil.which("ping"):
        return result(test, "ERROR", {"error": "ping utility not installed"})
    try:
        p = subprocess.run(["ping", "-c", str(count), "-W", "2", host],
                           capture_output=True, text=True, timeout=count * 3 + 3)
        return result(test, "PASS" if p.returncode == 0 else "FAIL",
                      {"host": host, "returncode": p.returncode,
                       "output_excerpt": (p.stdout + p.stderr)[-500:]},
                      (time.perf_counter() - start) * 1000)
    except subprocess.TimeoutExpired:
        return result(test, "FAIL", {"host": host, "error": "ping timed out"},
                      (time.perf_counter() - start) * 1000)

def route(test, destination):
    start = time.perf_counter()
    if not shutil.which("ip"):
        return result(test, "ERROR", {"error": "iproute2 'ip' command not installed"})
    try:
        p = subprocess.run(["ip", "route", "show", destination],
                           capture_output=True, text=True, timeout=3)
        out = p.stdout.strip()
        return result(test, "PASS" if p.returncode == 0 and out else "FAIL",
                      {"destination": destination, "route": out},
                      (time.perf_counter() - start) * 1000)
    except subprocess.TimeoutExpired:
        return result(test, "ERROR", {"destination": destination, "error": "route lookup timed out"},
                      (time.perf_counter() - start) * 1000)

def iperf(test, host, duration=5, port=5201):
    start = time.perf_counter()
    if not shutil.which("iperf3"):
        return result(test, "ERROR", {"error": "iperf3 not installed"})
    try:
        p = subprocess.run(["iperf3", "-c", host, "-p", str(port), "-t", str(duration), "-J"],
                           capture_output=True, text=True, timeout=duration + 10)
        if p.returncode != 0:
            return result(test, "FAIL", {"host": host, "stderr": p.stderr[-500:]},
                          (time.perf_counter() - start) * 1000)
        data = json.loads(p.stdout)
        end = data.get("end", {}).get("sum_received", {})
        bps = end.get("bits_per_second")
        return result(test, "PASS", {"host": host, "port": port,
                                     "received_mbps": round(bps / 1_000_000, 3) if bps else None},
                      (time.perf_counter() - start) * 1000)
    except (subprocess.TimeoutExpired, json.JSONDecodeError) as exc:
        return result(test, "ERROR", {"host": host, "error": str(exc)},
                      (time.perf_counter() - start) * 1000)

def execute(config):
    if config.get("mode") == "demo":
        return config["demo_results"]
    output = []
    for t in config.get("tests", []):
        kind = t["type"]
        if kind == "ping":
            output.append(ping(t["name"], t["host"], t.get("count", 3)))
        elif kind == "route":
            output.append(route(t["name"], t["destination"]))
        elif kind == "iperf3":
            output.append(iperf(t["name"], t["host"], t.get("duration", 5),
                                t.get("port", 5201)))
        else:
            output.append(result(t["name"], "ERROR", {"error": f"Unsupported type: {kind}"}))
    return output
