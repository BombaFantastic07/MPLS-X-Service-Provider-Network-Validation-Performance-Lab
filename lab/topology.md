# MPLS-X topology and addressing worksheet

Use this as a planning worksheet, not a pre-validated topology.

| Node | Role | Example loopback | Notes |
|---|---|---|---|
| PE1 | Provider Edge | 10.255.0.1/32 | VRF CUST_A and CUST_B |
| P1 | Provider core | 10.255.0.2/32 | MPLS transit |
| PE2 | Provider Edge | 10.255.0.3/32 | Remote customer attachment |

Example customer addressing (overlap intentionally demonstrates VRF separation):

- CUST_A site 1: 10.10.10.0/24
- CUST_A site 2: 10.10.20.0/24
- CUST_B site 1: 10.10.10.0/24

Do not reuse these prefixes outside an isolated lab. Adapt interfaces, route distinguishers,
route targets, IGP and BGP ASNs to your actual topology.
