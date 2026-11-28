# Scenario 04: Nuclear Control Rod Hydraulic Stability Verifier

* **Catalog Slug:** `04_nuclear_control_rod_verifier`
* **Sector / Domain:** ICS / Nuclear Generation / Safety Instrumented Systems (SIS)
* **Primary Cartridge:** `ics-guard` (`aryo ics`)
* **Subnet & Topology:** Isolated SSFS bridge subnet (9 containers: `matrix-nexus`, 3 Sentinel SIS boundary guards, 3 hydraulic control-rod drive PLC simulators, 1 Triconex/SIS attack apparatus)

---

## 1. Operational Overview & Threat Model
Models a Small Modular Reactor (SMR) / pressurized water reactor control-rod drive mechanism (CRDM) protected by a Safety Instrumented System (SIS) and hydraulic scram interlocks.

* **Threat Vector:** TRITON / TRISIS-class SIS logic tampering attempting to suppress emergency scram trips or induce uncommanded control-rod withdrawal reactivity spikes.
* **Defense Invariant:** Sub-120 ns deterministic SIS protocol inspection, Nagumo CBF reactivity/thermal invariance, and physical actuator air-gap latching.

---

## 2. Provision & Launch Commands (`UP`)
```bash
aryo scenario provision 04_nuclear_control_rod_verifier
aryo scenario up 04_nuclear_control_rod_verifier
```

---

## 3. Display Live Containers & Telemetry Results
```bash
aryo matrix scenario status --name 04_nuclear_control_rod_verifier
curl -s http://localhost:9443/api/v1/fleet/nodes | jq .
docker logs --tail 30 matrix-edge-01-04_nuclear_control_rod_verifier
```

---

## 4. Test, Audit Attacks & Generate Compliance Reports
```bash
# 1. Verify deterministic SIS/CBF gates & actuator air-gap latch
aryo ics bench
aryo ics verify-cbf
aryo ics airgap-status

# 2. Execute TRITON SIS logic tamper & HIL physics verification harnesses
aryo lab ics-triton-sis
aryo lab ics-airgap-tripwire
aryo lab hil --duration 30

# 3. Generate compliance & safety assurance reports
nexus-ctl report cmmc
aryo report scada
aryo report nis2
```

---

## 5. Teardown Commands (`DOWN`)
```bash
aryo scenario down 04_nuclear_control_rod_verifier
aryo matrix scenario status --name 04_nuclear_control_rod_verifier
```
