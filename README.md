# IoT-Based Smart Fire Detection and Alert System

[![Repository audit](https://github.com/Irha-Fatimaa/iot-smart-fire-detection-packet-tracer/actions/workflows/tests.yml/badge.svg)](https://github.com/Irha-Fatimaa/iot-smart-fire-detection-packet-tracer/actions/workflows/tests.yml)

An educational Cisco Packet Tracer project that connects local IoT fire-detection behavior with a segmented, resilient smart-city network design. The repository contains two complementary simulations: a domestic sensor-and-actuator demonstration and a four-zone network with hierarchical switching, dynamic routing, gateway redundancy, link aggregation, access controls, and centralized services.

> **Safety notice:** This is a classroom network simulation. It is not a certified fire alarm, emergency dispatch platform, or production network design, and it must not be used to protect people or property.

## Topology previews

### Part 1 - Domestic IoT automation

![Domestic IoT topology with kitchen, garage, and bedroom zones](assets/part-01-domestic-topology.png)

The domestic simulation models smoke detection and local responses across three rooms. Connected devices include smoke detectors, sprinklers, windows or doors, a siren, switches, a home gateway, and a smartphone endpoint.

### Part 2 - Smart-city network

![Smart-city topology with four network zones and redundant distribution switches](assets/part-02-city-topology.jpg)

The city-scale simulation separates Hospital, University, Commercial, and Residential zones and connects them to redundant distribution switches, a core gateway, and centralized IoT, Syslog, and NTP services.

## Project objectives

- Demonstrate how environmental sensors can drive simulated local alerts and actuator behavior.
- Separate city zones with VLANs and a VLSM IPv4 addressing plan.
- Explore gateway redundancy with HSRP and link aggregation with LACP EtherChannel.
- Exchange routes through RIPv2 in a compact educational topology.
- Apply access-layer protections such as sticky MAC port security and unused-port shutdown.
- Centralize simulated IoT registration, event logging, and time synchronization.
- Provide repeatable manual checks for connectivity, routing, redundancy, and security behavior.

## Repository contents

```text
iot-smart-fire-detection-packet-tracer/
├── .github/workflows/tests.yml
├── assets/
│   ├── part-01-domestic-topology.png
│   └── part-02-city-topology.jpg
├── docs/
│   ├── addressing-plan.md
│   ├── network-design.md
│   ├── simulation-files.md
│   └── testing-guide.md
├── reports/
│   └── project_report_public.pdf
├── simulations/
│   ├── part-01-domestic-iot-fire-detection.pkt
│   └── part-02-smart-city-network.pkt
├── tests/
│   └── repository_audit.py
├── .gitattributes
├── .gitignore
└── README.md
```

## Requirements

- Windows, macOS, or Linux computer supported by Cisco Packet Tracer
- A compatible Cisco Packet Tracer installation
- A Cisco account if requested by the application
- Python 3.9 or newer only for the repository audit; Python is not needed to open the simulations

The precise authoring version is not recorded. Start with the latest stable Packet Tracer release available through Cisco's [Getting Started with Cisco Packet Tracer](https://www.cisco.com/site/us/en/learn/training-certifications/training/netacad/index.html) resources. If Packet Tracer reports that a file was created by a different version, open it with a compatible release and save a personal copy rather than overwriting the repository file.

## Run the project on Windows

### 1. Download or clone the repository

With Git:

```powershell
git clone https://github.com/Irha-Fatimaa/iot-smart-fire-detection-packet-tracer.git
cd iot-smart-fire-detection-packet-tracer
```

Alternatively, select **Code -> Download ZIP** on GitHub and extract the archive.

### 2. Open Part 1

1. Start Cisco Packet Tracer.
2. Select **File -> Open**.
3. Open:

   ```text
   simulations/part-01-domestic-iot-fire-detection.pkt
   ```

4. Allow the topology to initialize in **Realtime** mode.
5. Inspect the kitchen, garage, and bedroom zones and their connected detectors and actuators.
6. Use the available Packet Tracer environment or device controls to vary the simulated conditions.
7. Observe whether the configured alert and actuator states respond as expected.

### 3. Open Part 2

1. Select **File -> Open** again.
2. Open:

   ```text
   simulations/part-02-smart-city-network.pkt
   ```

3. Allow links to converge before testing connectivity.
4. Review the four colored zones, distribution pair, core gateway, and server area.
5. Follow the commands and checks in [docs/testing-guide.md](docs/testing-guide.md).

## Run on macOS or Linux

The simulation workflow is the same: start Packet Tracer, select **File -> Open**, and open each file under `simulations/`. Terminal syntax is only required for cloning and running the repository audit.

```bash
git clone https://github.com/Irha-Fatimaa/iot-smart-fire-detection-packet-tracer.git
cd iot-smart-fire-detection-packet-tracer
python3 tests/repository_audit.py
```

## Suggested verification commands

Open the relevant router or multilayer-switch CLI and use read-only commands such as:

```text
show ip interface brief
show vlan brief
show etherchannel summary
show standby brief
show ip route
show port-security interface fastEthernet 0/10
```

Command availability depends on the selected device model and the configuration stored in the simulation. See the [testing guide](docs/testing-guide.md) for expected observations and safe restoration steps.

## Addressing summary

| Zone | VLAN | Network | Virtual gateway |
|---|---:|---:|---:|
| Hospital | 10 | `192.168.0.0/26` | `192.168.0.1` |
| University | 20 | `192.168.0.64/26` | `192.168.0.65` |
| Commercial | 30 | `192.168.0.128/27` | `192.168.0.129` |
| Residential | 40 | `192.168.0.160/27` | `192.168.0.161` |
| Management | 99 | `192.168.0.192/28` | `192.168.0.193` |
| Server segment | - | `192.168.0.208/28` | topology-specific |

The complete plan, including point-to-point links and reserved ranges, appears in [docs/addressing-plan.md](docs/addressing-plan.md).

## Architecture

```mermaid
flowchart TB
    Sensors["Smoke and temperature inputs"] --> Local["Local IoT control"]
    Local --> Actuators["Siren and simulated actuators"]
    Local --> Access["Zone access switches"]
    Access --> Distribution["Redundant distribution layer"]
    Distribution --> Core["Core gateway and services"]
```

The design separates local automation from network transport. This distinction is important: a local alert can be modeled independently, while the city-scale file demonstrates how telemetry and management traffic may be segmented and routed.

## Automated repository audit

The audit does not execute Cisco Packet Tracer. It verifies that the repository is complete and that the proprietary binary files remain unchanged.

Windows:

```powershell
py tests\repository_audit.py
```

macOS or Linux:

```bash
python3 tests/repository_audit.py
```

GitHub Actions runs the same audit after every push and pull request. Interactive network behavior must still be tested manually in Packet Tracer.

## Documentation

- [Network design](docs/network-design.md)
- [Addressing plan](docs/addressing-plan.md)
- [Testing guide](docs/testing-guide.md)
- [Simulation files and checksums](docs/simulation-files.md)
- [Public project report](reports/project_report_public.pdf)

## Limitations

- Packet Tracer approximates devices and protocols; observed behavior may differ from physical hardware.
- The two files demonstrate complementary levels of the concept rather than a deployed end-to-end emergency service.
- Redundancy reduces some failure risks but does not guarantee uninterrupted service.
- Alert thresholds and simulated actuators are educational parameters, not engineering or regulatory specifications.
- No physical detectors, emergency-service integration, cloud platform, or certified life-safety equipment is included.

## Contributor

**Irha Fatima**  
Co-Lead Network Architect, Infrastructure Scripter, and Security Engineer

Primary contribution areas include network topology design, CLI configuration, HSRP, LACP EtherChannel, VLAN and VLSM implementation, routing, port security, access controls, and simulation verification.

## Intellectual property notice

Cisco and Cisco Packet Tracer are trademarks or registered trademarks of Cisco and/or its affiliates. This independent educational project is not affiliated with or endorsed by Cisco.

The `.pkt` files and project documentation are shared for portfolio review and academic evaluation. Copyright © Irha Fatima. No open-source license is granted.
