# Scenario 02: IEEE C37.118 Synchrophasor Grid Frequency & ROCOF Cascade Guard

* **Catalog Slug:** `02_synchrophasor_grid_stability`
* **Sector / Domain:** ICS / Energy / Wide-Area Transmission Grids
* **Primary Cartridge:** `ics-guard` (`aryo ics`)
* **Subnet & Topology:** Isolated SSFS bridge subnet (9 containers: `matrix-nexus`, 3 Sentinel PMU guards, 3 Phasor Measurement Unit device simulators, 1 apparatus generator)

---

## 1. Operational Overview & Threat Model
Models a wide-area transmission grid monitored by **IEEE C37.118 synchrophasors (PMUs)** streaming GPS-synchronized phase angle, frequency (50/60 Hz), and Rate of Change of Frequency (ROCOF) telemetry.

* **Threat Vector:** False Data Injection Attacks (FDIA), GPS time-spoofing phase shifts, and harmonic distortion (THD) injections crafted to deceive Automatic Generation Control (AGC) into triggering under-frequency load shedding (UFLS) blackouts.
* **Defense Invariant:** Deterministic sub-120 ns PMU frame verification paired with cross-modal swing-equation physics and harmonic stability validation.

---

## 2. Provision & Launch Commands (`UP`)
```bash
aryo scenario provision 02_synchrophasor_grid_stability
aryo scenario up 02_synchrophasor_grid_stability
```

---

## 3. Display Live Containers & Telemetry Results
```bash
aryo matrix scenario status --name 02_synchrophasor_grid_stability
curl -s http://localhost:9443/api/v1/fleet/nodes | jq .
docker logs --tail 30 matrix-edge-01-02_synchrophasor_grid_stability
```

---

## 4. Test, Audit Attacks & Generate Compliance Reports
```bash
# 1. Verify Tier-1 ICS latency & physical air-gap posture
aryo ics bench
aryo ics verify-cbf
aryo ics airgap-status

# 2. Execute PMU harmonic distortion, ROCOF cascade & FDIA causality audits
aryo lab ics-pmu-harmonics
aryo lab power-grid
aryo lab fdia

# 3. Export regulatory compliance evidence
nexus-ctl report cmmc
aryo report scada
aryo report nis2
```

---

## 5. Teardown Commands (`DOWN`)
```bash
aryo scenario down 02_synchrophasor_grid_stability
aryo matrix scenario status --name 02_synchrophasor_grid_stability
```
