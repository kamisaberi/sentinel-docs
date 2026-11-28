# Scenario 05: Municipal Drinking Water Chlorine / NaOH Overdose Interlock

* **Catalog Slug:** `05_drinking_water_dosing_guard`
* **Sector / Domain:** ICS / Municipal Water & Wastewater Treatment
* **Primary Cartridge:** `ics-guard` (`aryo ics`)
* **Subnet & Topology:** Isolated SSFS bridge subnet (9 containers: `matrix-nexus`, 3 Sentinel dosing guards, 3 Modbus TCP dosing PLC simulators on `:15701`–`:15703`, 1 dual-PCAP apparatus on `:18205`)

---

## 1. Operational Overview & Threat Model
Models a municipal drinking water treatment facility (modeled after the Oldsmar, Florida sodium hydroxide incident) where chemical dosing pumps, pH analyzers, and chlorine residual sensors are controlled via **Modbus TCP (`TCP :502`)**.

* **Threat Vector:** Unauthorized remote HMI / adversary Modbus `FC05` (Write Single Coil) and `FC06` (Write Single Register) commands attempting to raise lye (NaOH) or chlorine dosing concentrations by 100× above potable safety thresholds.
* **Defense Invariant:** Sub-15 ns deterministic Modbus write-lock (`REJECT_MODBUS_UNAUTHORIZED_WRITE`), chemical pH causality verification, and AI TRiSM SCADA copilot prompt defense.

---

## 2. Provision & Launch Commands (`UP`)
```bash
aryo scenario provision 05_drinking_water_dosing_guard
aryo scenario up 05_drinking_water_dosing_guard
```

---

## 3. Display Live Containers & Telemetry Results
```bash
aryo matrix scenario status --name 05_drinking_water_dosing_guard
curl -s http://localhost:9443/api/v1/fleet/nodes | jq .
docker logs --tail 30 matrix-edge-01-05_drinking_water_dosing_guard
```

---

## 4. Test, Audit Attacks & Generate Compliance Reports
```bash
# 1. Verify Modbus FC03 allow / FC05 write-lock & AI TRiSM copilot guard
aryo ics bench
aryo ics verify-modbus
aryo trism test-jailbreak
aryo ics airgap-status

# 2. Execute Modbus tamper & chemical pH/gas attack audit harnesses
aryo lab ics-modbus-tamper
aryo lab chemical-gas

# 3. Export CMMC 2.0, IEC 62443 & EU NIS2 compliance reports
nexus-ctl report cmmc
aryo report scada
aryo report nis2

# 4. Promote validated water twin to a bare-metal production blueprint
sentinel-ctl blueprint from-scenario 05_drinking_water_dosing_guard --site WaterPlant-North-01 --interface ens160 --af-xdp ZEROCOPY
```

---

## 5. Teardown Commands (`DOWN`)
```bash
aryo scenario down 05_drinking_water_dosing_guard
aryo matrix scenario status --name 05_drinking_water_dosing_guard
```
