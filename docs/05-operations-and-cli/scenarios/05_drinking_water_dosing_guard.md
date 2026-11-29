# Scenario 05: `05_drinking_water_dosing_guard` — Municipal Water Chlorine / NaOH Overdose Interlock

## 1. Operational Overview & Threat Model
This digital twin models a **municipal drinking-water treatment plant** (inspired by the Oldsmar, Florida sodium hydroxide / chlorine dosing cyberattack). It protects chemical dosing pumps, pH analyzers, and SCADA PLCs (`TCP :502` Modbus TCP) from unauthorized `FC05`/`FC06` coil/register overdose writes, LLM copilot prompt injections, and zero-day Modbus exploits via autonomous honeynet vaccine synthesis.

* **Domain Cartridge:** `ics-guard` (`aryo-ics`, `12.40 ns` verified benchmark) + AI TRiSM + Honeynet Vaccine Synthesizer
* **Ingress Core:** Bus A (`AF_XDP` Modbus TCP `:502`)
* **Isolated Twin Subnet:** `10.240.105.0/24`
* **Catalog Location:** `~/.sentinel/scenarios/catalog/05_drinking_water_dosing_guard/scenario.yaml`

---

## 2. Architecture Schematic

```mermaid
flowchart LR
    subgraph SUBNET["Isolated Water Utility Twin Subnet: 10.240.105.0/24"]
        APP["matrix-apparatus-05_drinking_water_dosing_guard<br/>(Modbus Water PCAP + NaOH Overdose Replay :18205)"]
        PLC1["matrix-device-01<br/>(Chlorine Dosing PLC :15701->502)"]
        PLC2["matrix-device-02<br/>(NaOH pH Buffer PLC :15702->502)"]
        PLC3["matrix-device-03<br/>(Clarifier Flow PLC :15703->502)"]

        E1["matrix-edge-01<br/>Dosing-Guard-01 + ics_guard_dissector_plugin.so"]
        E2["matrix-edge-02<br/>pH-Guard-02 + INT8 AE"]
        E3["matrix-edge-03<br/>Intake-Guard-03"]

        NEX["matrix-nexus (10.240.105.10)<br/>gRPC :50051 |"REST :9443"| SSE :9444<br/>pack://ics-guard/web"]
    end

    APP -->|"Modbus FC03 Benign + FC05/06 Overdose"| E1 & E2 & E3
    E1 <--> PLC1
    E2 <--> PLC2
    E3 <--> PLC3
    E1 & E2 & E3 -->|"Alerts & Telemetry :50051"| NEX
```

---

## 3. Lifecycle Commands (Provision, Up, Status & Down)

### Provision & Launch
```bash
aryo scenario provision 05_drinking_water_dosing_guard --up
# Or launch directly if already provisioned:
aryo scenario up 05_drinking_water_dosing_guard
```

### Inspect Running Containers & Display Results
```bash
aryo matrix scenario status --name 05_drinking_water_dosing_guard
curl -s http://localhost:9443/api/v1/fleet/nodes | jq .
```

### Dismantle (Down)
```bash
aryo scenario down 05_drinking_water_dosing_guard
```

---

## 4. Attack Testing, Audits & Compliance Reporting

### Modbus, Chemical Physics, AI TRiSM & Honeynet Audits
```bash
# 1. Verify deterministic Modbus FC03 allow & FC05 write-lock
aryo ics verify-modbus
# Expected: Modbus FC03 Read: PASS | Modbus FC05 Write: REJECT_MODBUS_UNAUTHORIZED_WRITE

# 2. Run Lab Modbus tamper & chemical pH (#061) physical audits
aryo lab ics-modbus-tamper
aryo lab chemical-gas

# 3. Verify AI TRiSM SCADA copilot jailbreak blocking (< 650 ns)
aryo trism test-jailbreak

# 4. Run closed-loop honeynet vaccine synthesis test
bash /home/kami/sentinel-stack/tests/cli_individual/sentinel-artifact/14_synthesize_vaccine.sh --verbose
```

### Compliance Reports & Bare-Metal Production Promotion
```bash
nexus-ctl report cmmc
nexus-ctl report scada
sentinel-ctl blueprint from-scenario 05_drinking_water_dosing_guard \
  --site WaterPlant-North-01 --interface ens160 --af-xdp ZEROCOPY
```

---

## 5. Automated Verification Script References
* `/home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-ics/02_verify_modbus.sh`
* `/home/kami/sentinel-stack/tests/cli_individual/sentinel-ctl/40_blueprint_from_scenario.sh`
* `/home/kami/sentinel-stack/tests/cli_individual/aryo/05_scenario_up_down.sh`
