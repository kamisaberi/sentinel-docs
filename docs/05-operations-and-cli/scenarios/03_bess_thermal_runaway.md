# Scenario 03: Battery Energy Storage System (BESS) Thermal Runaway Early Warning

* **Catalog Slug:** `03_bess_thermal_runaway`
* **Sector / Domain:** ICS / Renewable Energy Storage (Utility-Scale Li-Ion BESS)
* **Primary Cartridge:** `ics-guard` (`aryo ics`)
* **Subnet & Topology:** Isolated SSFS bridge subnet (9 containers: `matrix-nexus`, 3 Sentinel BMS guards, 3 battery rack Modbus/BMS device simulators, 1 thermal-stress apparatus)

---

## 1. Operational Overview & Threat Model
Models a grid-scale lithium-ion Battery Energy Storage System (BESS) governed by Modbus TCP Battery Management System (BMS) controllers and HVAC rack cooling loops.

* **Threat Vector:** Unauthorized BMS Modbus write commands disabling rack cooling chillers or commanding excessive C-rate overcharging to induce exothermic lithium-ion thermal runaway (> 85 °C).
* **Defense Invariant:** Continuous-time RK4 thermal ODE coupled with a **Nagumo Control Barrier Function (CBF)** enforcing forward invariance inside the safe cell temperature envelope (`h(x) >= 0`).

---

## 2. Provision & Launch Commands (`UP`)
```bash
aryo scenario provision 03_bess_thermal_runaway
aryo scenario up 03_bess_thermal_runaway
```

---

## 3. Display Live Containers & Telemetry Results
```bash
aryo matrix scenario status --name 03_bess_thermal_runaway
curl -s http://localhost:9443/api/v1/fleet/nodes | jq .
docker logs --tail 30 matrix-edge-01-03_bess_thermal_runaway
```

---

## 4. Test, Audit Attacks & Generate Compliance Reports
```bash
# 1. Verify Nagumo CBF thermal safety invariance & Modbus write-lock
aryo ics bench
aryo ics verify-cbf
aryo ics verify-modbus
aryo ics airgap-status

# 2. Run closed-loop CBF reachability & HIL thermal runaway audits
aryo lab cbf
aryo lab ics-airgap-tripwire
aryo lab hil --duration 30

# 3. Export compliance reports
nexus-ctl report cmmc
aryo report scada
aryo report nis2
```

---

## 5. Teardown Commands (`DOWN`)
```bash
aryo scenario down 03_bess_thermal_runaway
aryo matrix scenario status --name 03_bess_thermal_runaway
```
