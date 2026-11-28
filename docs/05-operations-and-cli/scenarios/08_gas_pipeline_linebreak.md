# Scenario 08: Gas Pipeline Compressor Joukowsky Water-Hammer Guard

* **Catalog Slug:** `08_gas_pipeline_linebreak`
* **Sector / Domain:** ICS / Midstream Oil & Gas Transmission Pipelines
* **Primary Cartridge:** `ics-guard` (`aryo ics`)
* **Subnet & Topology:** Isolated SSFS bridge subnet (9 containers: `matrix-nexus`, 3 Sentinel compressor station guards, 3 DNP3/Modbus RTU valve & compressor controllers, 1 apparatus generator)

---

## 1. Operational Overview & Threat Model
Models a high-pressure transcontinental gas/liquid pipeline compressor station utilizing DNP3 and Modbus TCP RTUs to coordinate emergency block valves and variable-speed compressors.

* **Threat Vector:** Malicious slam-shut valve commands while upstream compressors remain at full head, inducing catastrophic **Joukowsky hydraulic pressure surge (water-hammer)** capable of rupturing pipe walls.
* **Defense Invariant:** Deterministic RTU command verification coupled with fluid-pressure transient ODE monitoring (sensor `#052`).

---

## 2. Provision & Launch Commands (`UP`)
```bash
aryo scenario provision 08_gas_pipeline_linebreak
aryo scenario up 08_gas_pipeline_linebreak
```

---

## 3. Display Live Containers & Telemetry Results
```bash
aryo matrix scenario status --name 08_gas_pipeline_linebreak
curl -s http://localhost:9443/api/v1/fleet/nodes | jq .
docker logs --tail 30 matrix-edge-01-08_gas_pipeline_linebreak
```

---

## 4. Test, Audit Attacks & Generate Compliance Reports
```bash
# 1. Verify deterministic RTU command gating & CBF barrier
aryo ics bench
aryo ics verify-modbus
aryo ics verify-cbf

# 2. Execute Joukowsky fluid-shock & sensor catalog audits
aryo lab fluid-shock
aryo sensor inspect s052

# 3. Export TSA Pipeline / IEC 62443 / NIS2 compliance reports
nexus-ctl report cmmc
aryo report scada
aryo report nis2
```

---

## 5. Teardown Commands (`DOWN`)
```bash
aryo scenario down 08_gas_pipeline_linebreak
aryo matrix scenario status --name 08_gas_pipeline_linebreak
```
