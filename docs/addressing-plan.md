# IPv4 Addressing Plan

The topology subdivides the private `192.168.0.0/24` block with variable-length subnet masks.

## Zone and service networks

| Purpose | VLAN | Network | Subnet mask | Usable range | Broadcast | Virtual/default gateway |
|---|---:|---:|---:|---:|---:|---:|
| Hospital | 10 | `192.168.0.0/26` | `255.255.255.192` | `192.168.0.1-62` | `192.168.0.63` | `192.168.0.1` |
| University | 20 | `192.168.0.64/26` | `255.255.255.192` | `192.168.0.65-126` | `192.168.0.127` | `192.168.0.65` |
| Commercial | 30 | `192.168.0.128/27` | `255.255.255.224` | `192.168.0.129-158` | `192.168.0.159` | `192.168.0.129` |
| Residential | 40 | `192.168.0.160/27` | `255.255.255.224` | `192.168.0.161-190` | `192.168.0.191` | `192.168.0.161` |
| Management | 99 | `192.168.0.192/28` | `255.255.255.240` | `192.168.0.193-206` | `192.168.0.207` | `192.168.0.193` |
| Server segment | - | `192.168.0.208/28` | `255.255.255.240` | `192.168.0.209-222` | `192.168.0.223` | topology-specific |

## Routed point-to-point links

| Link | Network | Usable addresses | Broadcast |
|---|---:|---:|---:|
| Core to primary distribution | `192.168.0.224/30` | `192.168.0.225-226` | `192.168.0.227` |
| Core to standby distribution | `192.168.0.228/30` | `192.168.0.229-230` | `192.168.0.231` |

The addresses from `192.168.0.232` through `192.168.0.255` remain outside the documented allocations and may be reserved for later lab expansion.

## Example infrastructure addresses

| Component | Address |
|---|---:|
| Core gateway interface toward services | `192.168.0.209` |
| IoT registration service | `192.168.0.210` |
| Syslog service | `192.168.0.211` |
| NTP service | `192.168.0.212` |
| Core side of primary point-to-point link | `192.168.0.225` |
| Primary distribution side | `192.168.0.226` |
| Core side of standby point-to-point link | `192.168.0.229` |
| Standby distribution side | `192.168.0.230` |

## Notes

- The virtual gateway is the address clients should use when HSRP is configured for that VLAN.
- Infrastructure addresses should be excluded from dynamic address pools.
- The `.pkt` files remain the authoritative source for the exact device-interface assignments.
