# Scenario 06: Commercial HVAC Chiller & Damper Hijack Optimizer

* **Catalog Slug:** `06_hvac_predictive_physics`
* **Sector / Domain:** ICS / Building Automation Systems (BAS) & Data Center Cooling
* **Primary Cartridge:** `ics-guard` (`aryo ics`)
* **Subnet & Topology:** Isolated SSFS bridge subnet (9 containers: `matrix-nexus`, 3 Sentinel BAS guards, 3 Modbus/BACnet chiller & damper controllers, 1 apparatus generator)

---

## 1. Operational Overview & Threat Model
Models a mission-critical hospital or hyperscale data center HVAC plant (chillers, variable-air-volume dampers, thermal storage) controlled over Modbus TCP / BACnet.

* **Threat Vector:** Compromised BAS engineering stations issuing synchronized damper closures or chiller compressor shutdowns to cause data-center thermal shutdown or cleanroom over-pressurization.
* **Defense Invariant:** Deterministic Modbus/BAS write-lock coupled with predictive thermal-lag ODE physics verification.

---

## 2. Provision & Launch Commands (`UP`)
```bash
aryo scenario provision 06_hvac_predictive_physics
aryo scenario up 06_hvac_predictive_physics
```

---

## 3. Display Live Containers & Telemetry Results
```bash
aryo matrix scenario status --name 06_hvac_predictive_physics
curl -s http://localhost:9443/api/v1/fleet/nodes | jq .
docker logs --tail 30 matrix-edge-01-06_hvac_predictive_physics
```

---

## 4. Test, Audit Attacks & Generate Compliance Reports
```bash
# 1. Verify Modbus BAS write-lock & thermal CBF gate
aryo ics bench
aryo ics verify-modbus
aryo ics verify-cbf

# 2. Execute SCADA fuzzing & closed-loop thermal HIL audits
aryo lab ics-modbus-tamper
aryo lab hil --duration 30

# 3. Export compliance reports
nexus-ctl report cmmc
aryo report scada
aryo report nis2
```

---

## 5. Teardown Commands (`DOWN`)
```bash
aryo scenario down 06_hvac_predictive_physics
aryo matrix scenario status --name 06_hvac_predictive_physics
```
