# MPLS-X — Service Provider Network Validation & Performance Lab

**Purpose:** A lab-oriented validation project for MPLS L3VPN concepts, customer route
separation, IP reachability, traffic performance and failure scenarios.

> **Evidence note:** `reports/sample_results.json` and `reports/sample_report.md` contain
> illustrative simulated results. They are not measurements from a running MPLS network.
> The included FRR snippets are templates that require adaptation and validation against
> the FRRouting version and features available in your lab.

## Project objectives

1. Model a provider core with PE/P routers and two customer sites.
2. Demonstrate the intended control-plane design for MPLS L3VPN.
3. Validate customer reachability and route isolation in a configured lab.
4. Measure throughput, latency, jitter and packet loss using real tools.
5. Document failure-injection and recovery test procedures.

## Reference architecture

```text
 CE-A1 -- PE1 ===== P1 ===== PE2 -- CE-A2
             \               /
              \             /
               PE1 ===== PE3 -- CE-B1

Customer A: VRF CUST_A
Customer B: VRF CUST_B
Provider core: IGP + MPLS transport + MP-BGP VPNv4
```

The diagram is conceptual. Build a topology appropriate to the images and features available
in your lab. The supplied FRR examples are starting fragments, not a turnkey configuration.

## Tooling

- EVE-NG or GNS3
- FRRouting (FRR) with MPLS/LDP and VRF support as applicable
- Linux `iproute2`
- `ping`, `traceroute`
- `iperf3` for throughput testing
- `tcpdump` / Wireshark for packet inspection
- Python 3.10+

## Quick start

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m mplex --config configs/demo.json --out reports
```

The demo run is offline and uses illustrative data.

For live measurements, install `iperf3`, `ping`, `ip` and configure `configs/lab.json` with
addresses from your own lab:

```bash
python -m mplex --config configs/lab.json --out reports
```

The live runner supports:
- ICMP reachability
- Linux route lookup
- `iperf3` client throughput (when installed and a server is listening)

It does not configure MPLS, prove VPN route-target policy correctness, or independently
verify label-switched paths. Those require router-side checks and packet/control-plane evidence.

## Useful router-side validation

Adapt to your FRR release and topology:

```bash
vtysh -c "show mpls ldp neighbor"
vtysh -c "show mpls table"
vtysh -c "show bgp ipv4 vpn"
vtysh -c "show ip route vrf CUST_A"
vtysh -c "show ip route vrf CUST_B"
```

Not all commands are available in every build. Record the exact command output and software
version in your own test evidence.

## Test methodology

- Define expected behaviour before execution.
- Verify VRF membership and route import/export on both PEs.
- Test positive reachability within each customer VPN.
- Test isolation using overlapping customer prefixes and explicit route-table checks.
- Run baseline and congestion traffic tests.
- Shut a core link or PE-facing link only in a controlled lab.
- Record convergence and recovery from timestamped observations.

## Folder layout

```text
MPLS-X/
├── mplex/
│   ├── __init__.py
│   ├── __main__.py
│   ├── runner.py
│   └── report.py
├── configs/
│   ├── demo.json
│   └── lab.json
├── lab/
│   ├── topology.md
│   └── frr/
│       ├── pe1-vrf-bgp.conf
│       └── core-ospf-mpls-notes.conf
├── testplans/
│   └── test_cases.md
├── reports/
│   ├── sample_results.json
│   └── sample_report.md
├── tests/
│   └── test_report.py
├── requirements.txt
└── LICENSE
```

## Portfolio evidence checklist

- [ ] Add your own EVE-NG/GNS3 topology screenshot.
- [ ] Save PE/P router configuration and command outputs.
- [ ] Prove each VRF route table and route-target policy.
- [ ] Capture MPLS labels in packet captures where possible.
- [ ] Run real iperf3 and ping tests with repeatable parameters.
- [ ] Replace sample results with actual measured results.
- [ ] Include failures as well as successful test cases.
