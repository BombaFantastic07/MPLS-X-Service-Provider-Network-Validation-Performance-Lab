# MPLS-X Sample Test Report

**Evidence classification: SIMULATED / ILLUSTRATIVE — NOT A LIVE MPLS LAB RESULT**

The following values are demonstration data to show how the project documents positive
and negative outcomes. They were not obtained from FRRouting, EVE-NG, GNS3, iperf3 or
physical network equipment.

- Total test cases: 5
- PASS: 4
- FAIL: 1
- ERROR: 0

| Test ID | Objective | Result | Illustrative observation |
|---|---|---:|---|
| VPN-A-001 | Customer A site reachability | PASS | Example successful reachability |
| VPN-B-001 | Customer B site reachability | PASS | Example successful reachability |
| ISO-001 | Cross-VRF isolation | PASS | Example expected blocked path |
| PERF-001 | Throughput baseline | PASS | Example 842.6 Mbps (not measured) |
| RES-001 | Core link failover | FAIL | Example 2450 ms vs 1000 ms target (not measured) |

## Interpretation

The sample report intentionally includes a failed resilience case. In a real lab, investigate
whether the recovery delay is caused by IGP convergence, BGP next-hop reachability, label
withdrawal, interface detection timers or host-side behaviour. Confirm the root cause using
timestamped router logs and packet captures before making a conclusion.
