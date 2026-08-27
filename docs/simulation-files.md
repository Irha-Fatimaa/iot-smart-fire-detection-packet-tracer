# Simulation Files and Integrity

The Cisco Packet Tracer files are proprietary binary documents. They cannot be meaningfully reviewed or executed by GitHub Actions, so the repository records their exact byte sizes and SHA-256 digests.

| File | Purpose | Size | SHA-256 |
|---|---|---:|---|
| `simulations/part-01-domestic-iot-fire-detection.pkt` | Local domestic sensor and actuator demonstration | 102,586 bytes | `b44f6583a622df92605af68694bb54e14e105e7688cb56f856ef4d2850bcdf75` |
| `simulations/part-02-smart-city-network.pkt` | Four-zone hierarchical network demonstration | 151,915 bytes | `dcf9e9c0fca4283e388c465ab32ad2a3ecacb3c02893ae9f3c2b7c7f5ee329fe` |

## Verify on Windows

From the repository root:

```powershell
Get-FileHash simulations\part-01-domestic-iot-fire-detection.pkt -Algorithm SHA256
Get-FileHash simulations\part-02-smart-city-network.pkt -Algorithm SHA256
```

## Verify on macOS or Linux

```bash
sha256sum simulations/part-01-domestic-iot-fire-detection.pkt
sha256sum simulations/part-02-smart-city-network.pkt
```

Matching hashes confirm that the files have not changed since this public package was prepared. They do not prove that every interactive behavior is configured correctly; use Packet Tracer and the manual testing guide for that purpose.

## Compatibility

The authoring version was not retained in the available project material. Use a current stable Cisco Packet Tracer release. If a compatibility warning appears, do not overwrite the repository files: save a new working copy and record the version used.
