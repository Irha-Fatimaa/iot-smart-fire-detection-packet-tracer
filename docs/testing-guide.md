# Packet Tracer Testing Guide

## Before testing

1. Keep the repository `.pkt` files unchanged.
2. Open a copy if you plan to shut interfaces, move cables, or change device settings.
3. Let protocol states settle in **Realtime** mode before recording results.
4. Save observations separately so a failed experiment does not alter the reference simulation.

## Part 1: domestic IoT simulation

Open `simulations/part-01-domestic-iot-fire-detection.pkt`.

### Visual and connectivity check

- Confirm the kitchen, garage, and bedroom zones are visible.
- Confirm each zone contains a smoke detector and local response devices.
- Confirm the local switches connect through the home gateway.
- Confirm the smartphone and siren endpoints are present.

### Behavior check

1. Note the initial state of each detector and actuator.
2. Use the simulation's available environmental or device controls to change one input at a time.
3. Record whether a single changed input produces the configured result.
4. If the file implements a combined condition, change both relevant inputs and observe the result.
5. Return the inputs to their starting states and confirm the alert clears or resets as configured.

Packet Tracer device controls can differ between versions. Use the device's **Config**, **Attributes**, or environmental controls that are actually available in your installation.

## Part 2: smart-city network

Open `simulations/part-02-smart-city-network.pkt` and wait until stable links turn green.

### 1. Interface and VLAN state

On the appropriate switches:

```text
show ip interface brief
show vlan brief
show interfaces trunk
```

Confirm that expected interfaces are up, access ports belong to their intended zone VLANs, and trunk links carry the required VLANs.

### 2. EtherChannel state

```text
show etherchannel summary
```

Confirm that the intended member links appear in a bundled port channel. Packet Tracer indicators and flags vary by platform, so record the actual output.

### 3. HSRP state

On both distribution switches:

```text
show standby brief
```

Confirm that one device is active and the other is standby for each configured group, and that the virtual addresses match the addressing plan.

### 4. Routing state

On the core gateway and routed distribution devices:

```text
show ip route
show ip protocols
```

Confirm that locally connected and dynamically learned networks are present. RIPv2-learned routes normally appear with an `R` code.

### 5. Endpoint connectivity

From a zone administration PC, test its virtual gateway first and then an allowed remote destination:

```text
ping <virtual-gateway-address>
ping <allowed-remote-address>
```

Record successful and failed probes. An intentionally blocked probe can be evidence that an access-control rule is working, but only when the expected policy is documented.

### 6. Controlled HSRP failover test

Perform this only in a disposable copy of the file.

1. Start a repeated ping from a zone PC to its virtual gateway or an allowed remote endpoint.
2. Record the active HSRP switch with `show standby brief`.
3. Administratively disable the tested VLAN interface or the relevant active path.
4. Observe packet loss and the standby-state transition.
5. Record the measured interruption; do not assume a particular duration.
6. Re-enable the interface and wait for the topology to stabilize.

Example restoration sequence:

```text
enable
configure terminal
interface vlan 10
no shutdown
end
```

### 7. Port-security check

On a protected access interface:

```text
show port-security interface fastEthernet 0/10
```

If you intentionally test a violation in a copy of the simulation, restore the legitimate connection afterward. Depending on the stored configuration, the interface may require an administrative shutdown followed by `no shutdown` after the violation source is removed.

## Result checklist

| Test | Pass condition |
|---|---|
| File opens | Packet Tracer loads the topology without a fatal error |
| Local IoT layout | Expected zones, sensors, and actuators are present |
| VLANs | Zone ports appear in their intended VLANs |
| Trunks | Required VLANs traverse intended trunk links |
| EtherChannel | Intended links are bundled consistently |
| HSRP | Active and standby roles appear with the documented virtual addresses |
| Routing | Expected connected and learned networks appear |
| Connectivity | Allowed paths succeed and intentionally restricted paths behave as documented |
| Failover | Standby transition is observed and the original state can be restored |
| Port security | Protected interface reports the configured security state |

## Interpretation

A successful Packet Tracer test demonstrates the behavior of this simulation under the tested conditions. It is not evidence that a physical fire-safety or municipal network deployment meets availability, security, or regulatory requirements.
