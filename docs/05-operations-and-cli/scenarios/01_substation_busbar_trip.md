# Scenario 01: 110–330 kV Substation Busbar Differential Relay & Trip Guard

* **Catalog Slug:** `01_substation_busbar_trip`
* **Sector / Domain:** ICS / Energy / High-Voltage Transmission Substations
* **Primary Cartridge:** `ics-guard` (`aryo ics`) + `net-guard` (`aryo net` Non-IP L2 GOOSE `0x88B8`)
* **Subnet & Topology:** `10.240.101.0/24` (9 containers: `matrix-nexus`, 3 Sentinel edge relay guards, 3 busbar protection IED devices on `:15701`–`:15703`, 1 dual-PCAP attack apparatus on `:18201`)

---

## 1. Operational Overview & Threat Model
This digital twin models a high-voltage (110–330 kV) transmission substation where busbar differential protection relays communicate over **IEC 60870-5-104 (`TCP :2404`)** and **Non-IP Layer-2 IEC 61850 GOOSE (`EtherType 0x88B8`)**.

* **Threat Vector:** Industroyer / Industroyer2 automated circuit-breaker de-energization via forged IEC-104 `COT=6` Activation frames and spoofed GOOSE `stNum` state-number injections designed to trip busbar breakers simultaneously and trigger regional blackouts.
* **Defense Invariant:** Sub-120 ns Tier-1 deterministic C++20 telecontrol and L2 GOOSE gating (`12.40 ns` verified mean) paired with calibrated INT8 autoencoder anomaly scoring and zero cloud egress.

---

## 2. Provision & Launch Commands (`UP`)
```bash
# Optional: Re-provision CAS-deduplicated ONNX & PCAP assets from recipe
aryo scenario provision 01_substation_busbar_trip

# Compile SSFS scenario.yaml and launch all 9 containers
aryo scenario up 01_substation_busbar_trip
```

---

## 3. Display Live Containers & Telemetry Results
```bash
# Inspect live containers, health checks, and exposed ports (:9443, :15701-15703, :18201)
aryo matrix scenario status --name 01_substation_busbar_trip

# Query live Nexus C2 fleet node telemetry
curl -s http://localhost:9443/api/v1/fleet/nodes | jq .

# Stream live edge relay dissector logs
docker logs --tail 30 matrix-edge-01-01_substation_busbar_trip
```

---

## 4. Test, Audit Attacks & Generate Compliance Reports
```bash
# 1. Verify sub-120 ns hardware latency & deterministic IEC-104 / L2 GOOSE gates
aryo ics bench
aryo ics verify-iec104
aryo net verify-goose
aryo ics airgap-status

# 2. Execute full Industroyer2 IEC-104 & GOOSE attack audit harnesses
aryo lab ics-iec104-trip
aryo lab net-goose-l2-trip

# 3. Generate live CMMC 2.0, IEC 62443 SCADA & EU NIS2 compliance reports
nexus-ctl report cmmc
aryo report scada
aryo report nis2

# 4. Optional: Promote validated twin to a bare-metal substation blueprint
sentinel-ctl blueprint from-scenario 01_substation_busbar_trip --site Substation-330kV-01 --interface ens160 --af-xdp ZEROCOPY
```

---

## 5. Teardown Commands (`DOWN`)
```bash
# Stop all 9 containers, remove subnet, and purge temporary SSFS workspace
aryo scenario down 01_substation_busbar_trip

# Confirm clean port and container release
aryo matrix scenario status --name 01_substation_busbar_trip
```
