# Network Design

## Two-part model

The project separates the concept into two Cisco Packet Tracer files.

### Part 1: local IoT behavior

The domestic topology models three spaces - kitchen, garage, and bedroom - with smoke detectors and simulated response devices. Local switching and a home gateway connect the endpoints. The topology is intended to demonstrate observable sensor-to-actuator behavior in Packet Tracer rather than represent certified fire-control circuitry.

### Part 2: city-scale communication

The second topology expands the concept into four network zones:

- Hospital
- University
- Commercial
- Residential

Each zone contains local endpoints and an access switch. The access layer connects to a redundant distribution pair, which connects to a core gateway and server segment.

## Logical layers

| Layer | Main responsibility | Example components |
|---|---|---|
| IoT edge | Model local conditions and responses | Smoke detector, temperature monitor, siren, simulated actuators |
| Access | Connect zone endpoints and enforce basic port policy | Cisco 2960 access switches |
| Distribution | Inter-VLAN routing and gateway redundancy | Cisco 3560 multilayer switches |
| Core/services | Interconnect distribution and centralized services | Cisco 2911 gateway, IoT server, Syslog server, NTP server |

## Networking concepts represented

### VLAN segmentation

The four operating zones use separate VLANs. A management VLAN provides a distinct administrative segment. This reduces the size of each broadcast domain and creates clear logical boundaries for routing and policy tests.

### VLSM addressing

The `192.168.0.0/24` block is divided according to the relative size of each segment. The two larger zones use `/26` networks, the next two use `/27`, and the smaller management, server, and point-to-point segments use narrower subnets.

### HSRP

The distribution switches model a shared virtual default gateway for zone VLANs. One switch can be active while the other remains available as standby. Actual convergence time depends on the stored configuration and Packet Tracer's protocol implementation; it should be measured rather than assumed.

### LACP EtherChannel

Parallel links can be combined into logical port channels. EtherChannel is used to explore additional aggregate capacity and link resilience while keeping the bundled interfaces logically consistent.

### Dynamic routing

RIPv2 exchanges IPv4 route information between the routed layers. It is suitable for demonstrating classless route advertisement in this compact lab. A larger design would normally evaluate a scalable link-state protocol such as OSPF.

### Access-layer security

The project explores sticky MAC learning, a one-address maximum on selected access ports, shutdown behavior after a violation, and disabling unused ports. These are lab controls and are not a complete security architecture.

### Centralized services

The topology includes conceptual services for IoT registration, Syslog collection, and NTP. Their presence allows students to discuss centralized monitoring and consistent device time. Service behavior should be verified inside the `.pkt` file before making a test claim.

## Design boundary

This repository documents what the topology is designed to demonstrate. It does not claim compliance with fire codes, electrical standards, cybersecurity standards, municipal requirements, or service-availability guarantees. Real deployments require qualified engineering, approved life-safety equipment, physical testing, and regulatory review.
