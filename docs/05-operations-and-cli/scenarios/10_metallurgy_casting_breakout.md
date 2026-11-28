# Scenario 10: Continuous Metallurgy Caster Mold Phase-Plane Breakout Guard

* **Catalog Slug:** `10_metallurgy_casting_breakout`
* **Sector / Domain:** ICS / Heavy Industry & Steel/Metallurgy Smelting
* **Primary Cartridge:** `ics-guard` (`aryo ics`)
* **Subnet & Topology:** Isolated SSFS bridge subnet (9 containers: `matrix-nexus`, 3 Sentinel caster guards, 3 mold thermocouple & withdrawal-roll PLC simulators, 1 apparatus generator)

---

## 1. Operational Overview & Threat Model
Models a continuous steel casting mill where copper mold thermocouple arrays and molten-metal withdrawal speed drives are synchronized via Modbus TCP to prevent catastrophic liquid-steel mold breakouts.

* **Threat Vector:** Adversaries manipulating caster withdrawal speeds or falsifying mold thermocouple profiles to cause shell tearing and molten-steel breakout onto the foundry floor.
* **Defense Invariant:** Nagumo CBF thermal phase-plane invariance paired with deterministic PLC write-lock enforcement.

---

## 2. Provision & Launch Commands (`UP`)
```bash
aryo scenario provision 10_metallurgy_casting_breakout
aryo scenario up 10_metallurgy_casting_breakout
```

---

## 3. Display Live Containers & Telemetry Results
```bash
aryo matrix scenario status --name 10_metallurgy_casting_breakout
curl -s http://localhost:9443/api/v1/fleet/nodes | jq .
docker logs --tail 30 matrix-edge-01-10_metallurgy_casting_breakout
```

---

## 4. Test, Audit Attacks & Generate Compliance Reports
```bash
# 1. Verify thermal CBF invariance & Modbus write-lock
aryo ics bench
aryo ics verify-cbf
aryo ics verify-modbus

# 2. Execute HIL thermal phase-plane & CBF reachability audits
aryo lab cbf
aryo lab hil --duration 30

# 3. Export compliance reports
nexus-ctl report cmmc
aryo report scada
aryo report nis2
```

---

## 5. Teardown Commands (`DOWN`)
```bash
aryo scenario down 10_metallurgy_casting_breakout
aryo matrix scenario status --name 10_metallurgy_casting_breakout
```
