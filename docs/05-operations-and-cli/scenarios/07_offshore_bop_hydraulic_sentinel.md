# Scenario 07: Offshore Subsea BOP Hydraulic Shear-Ram Pressure Sentinel

* **Catalog Slug:** `07_offshore_bop_hydraulic_sentinel`
* **Sector / Domain:** ICS / Offshore Oil & Gas / Subsea Wellhead Control
* **Primary Cartridge:** `ics-guard` (`aryo ics`)
* **Subnet & Topology:** Isolated SSFS bridge subnet (9 containers: `matrix-nexus`, 3 Sentinel subsea MUX guards, 3 BOP hydraulic accumulator & annular pressure controllers, 1 apparatus generator)

---

## 1. Operational Overview & Threat Model
Models an offshore drilling platform's Blowout Preventer (BOP) hydraulic control pod, monitoring accumulator pressure, Annular Pressure Buildup (APB, sensor `#256`–`#260`), and blind shear-ram actuation commands over subsea MUX umbilical links.

* **Threat Vector:** Unauthorized hydraulic bleed commands or spoofed annular pressure telemetry intended to prevent emergency shear-ram closure during a kick event.
* **Defense Invariant:** Sub-120 ns deterministic actuator gating, fluid-shock ODE verification, and physical air-gap latch enforcement.

---

## 2. Provision & Launch Commands (`UP`)
```bash
aryo scenario provision 07_offshore_bop_hydraulic_sentinel
aryo scenario up 07_offshore_bop_hydraulic_sentinel
```

---

## 3. Display Live Containers & Telemetry Results
```bash
aryo matrix scenario status --name 07_offshore_bop_hydraulic_sentinel
curl -s http://localhost:9443/api/v1/fleet/nodes | jq .
docker logs --tail 30 matrix-edge-01-07_offshore_bop_hydraulic_sentinel
```

---

## 4. Test, Audit Attacks & Generate Compliance Reports
```bash
# 1. Verify Modbus/hydraulic write-lock & air-gap latch
aryo ics bench
aryo ics verify-modbus
aryo ics airgap-status

# 2. Execute subsea APB fluid-shock & marine-subsea audits
aryo lab fluid-shock
aryo lab marine-subsea

# 3. Export compliance reports
nexus-ctl report cmmc
aryo report scada
aryo report nis2
```

---

## 5. Teardown Commands (`DOWN`)
```bash
aryo scenario down 07_offshore_bop_hydraulic_sentinel
aryo matrix scenario status --name 07_offshore_bop_hydraulic_sentinel
```
