# MPLS-X test plan

**Important:** The table defines intended test cases. Results are not implied by the plan.

| ID | Test objective | Procedure | Expected result | Evidence |
|---|---|---|---|---|
| VPN-001 | Customer A intra-VPN reachability | Ping between A sites | Reachable | Ping output + VRF routes |
| VPN-002 | Customer B intra-VPN reachability | Ping between B sites | Reachable | Ping output + VRF routes |
| ISO-001 | Cross-VRF isolation | Attempt reachability across customer VRFs | Blocked unless explicitly routed | VRF route tables + ping |
| MPLS-001 | Label forwarding | Inspect MPLS forwarding table and packet capture | Expected label operation | `show mpls table`, PCAP |
| BGP-001 | VPN route exchange | Inspect VPNv4 BGP routes | Correct RD/RT import/export | BGP output |
| PERF-001 | Throughput baseline | Run iperf3 with fixed duration/parallelism | Record measured Mbps | iperf3 JSON |
| PERF-002 | Latency under load | Ping while iperf3 runs | Record RTT distribution | Ping logs |
| RES-001 | Core link failure | Shut a lab core link | Traffic recovers within defined target | Timestamped logs |
| QOS-001 | Traffic class treatment | Send marked traffic under congestion | Policy-specific treatment observed | DSCP capture + counters |

For every run, record topology, software version, test date, source/destination, traffic rate,
expected result, actual result, pass/fail decision and supporting evidence.
