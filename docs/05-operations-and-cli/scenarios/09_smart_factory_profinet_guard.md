# Scenario 09: Smart Factory S7-1500 / Profinet Assembly Line Guard

* **Catalog Slug:** `09_smart_factory_profinet_guard`
* **Sector / Domain:** ICS / Discrete Manufacturing & Automotive Assembly
* **Primary Cartridge:** `ics-guard` (`aryo ics`)
* **Subnet & Topology:** Isolated SSFS bridge subnet (9 containers: `matrix-nexus`, 3 Sentinel assembly-cell guards, 3 Siemens S7-1500 PLC simulators, 1 Stuxnet/S7Comm attack apparatus)

---

## 1. Operational Overview & Threat Model
Models a high-speed automated manufacturing floor orchestrated by **Siemens S7-1500 PLCs (`TCP :102`, S7Comm / Profinet)**.

* **Threat Vector:** Stuxnet-class remote `S7Comm CPU STOP (0x29)` commands, unauthorized OB1 logic downloads, and centrifuge/spindle overspin frequency manipulations targeting production PLCs.
* **Defense Invariant:** Deterministic sub-15 ns S7Comm header dissection (`REJECT_S7_CPU_STOP`) paired with live neural traffic anomaly detection.

---

## 2. Provision & Launch Commands (`UP`)
```bash
aryo scenario provision 09_smart_factory_profinet_guard
aryo scenario up 09_smart_factory_profinet_guard
```

---

## 3. Display Live Containers & Telemetry Results
```bash
aryo matrix scenario status --name 09_smart_factory_profinet_guard
curl -s http://localhost:9443/api/v1/fleet/nodes | jq .
docker logs --tail 30 matrix-edge-01-09_smart_factory_profinet_guard
```

---

## 4. Test, Audit Attacks & Generate Compliance Reports
```bash
# 1. Verify S7Comm 0x29 CPU STOP interception & latency SLA
aryo ics bench
aryo ics verify-s7
aryo ics airgap-status

# 2. Execute Stuxnet S7 runaway & SCADA fuzzer audit harnesses
aryo lab ics-s7-runaway
aryo lab fuzzer

# 3. Export IEC 62443 & NIS2 manufacturing compliance reports
nexus-ctl report cmmc
aryo report scada
aryo report nis2
```

---

## 5. Teardown Commands (`DOWN`)
```bash
aryo scenario down 09_smart_factory_profinet_guard
aryo matrix scenario status --name 09_smart_factory_profinet_guard
```
