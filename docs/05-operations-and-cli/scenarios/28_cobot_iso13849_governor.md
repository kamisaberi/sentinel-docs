# Scenario 28: `28_cobot_iso13849_governor` — Cobot ISO 13849 PL-e EtherCAT (0x88A4) Accel Clamp

## 1. Operational Overview & Threat Model
This digital twin models an industrial **collaborative robot (cobot) workcell governed by ISO 13849-1 Performance Level e (PL-e)** functional safety standards. Intercepting Non-IP Layer-2 EtherCAT (`EtherType 0x88A4`) Process Data Objects (PDOs), it enforces strict joint acceleration and torque boundary clamping. The scenario neutralizes spoofed EtherCAT injection attacks attempting to induce lethal robotic arm velocity surges inside human-occupied collaborative workzones.

* **Domain Cartridge:** `motion-guard` (`aryo-motion`, `14.02 ns` verified benchmark)
* **Ingress Core:** Bus A (`AF_PACKET` Raw L2 `0x88A4` EtherCAT)
* **Isolated Twin Subnet:** `10.240.128.0/24` (`matrix_28_cobot_iso13849_governor_28_cobot_iso13849_governor-net`)
* **Catalog Location:** `~/.sentinel/scenarios/catalog/28_cobot_iso13849_governor/scenario.yaml`

---

## 2. Architecture Schematic

```mermaid
flowchart LR
    subgraph SUBNET["Isolated Cobot Workcell Twin Subnet: 10.240.128.0/24"]
        APP["matrix-apparatus-28_cobot_iso13849_governor<br/>(EtherCAT PDO Generator & Joint Surge Blaster :18228)"]
        D1["matrix-device-01<br/>(Cobot-Servo-Drive-01 :15701->502)"]
        D2["matrix-device-02<br/>(Safety-PLC-Gateway :15702->502)"]
        D3["matrix-device-03<br/>(Laser-Curtain-Sensor :15703->502)"]

        E1["matrix-edge-01 (10.240.128.101)<br/>EtherCAT-Clamp-01 + motion_guard.so"]
        E2["matrix-edge-02 (10.240.128.102)<br/>ISO13849-Safety-Gate-02 + PL-e Clamp"]
        E3["matrix-edge-03 (10.240.128.103)<br/>Torque-Sentry-03"]

        NEX["matrix-nexus (10.240.128.10)<br/>gRPC :50051 • REST :9443 • SSE :9444"]
    end

    APP -->|"EtherCAT 0x88A4 Joint Surge Spike"| E1 & E2 & E3
    E1 <--> D1
    E2 <--> D2
    E3 <--> D3
    E1 & E2 & E3 -->|"Kinematic Clamp Telemetry :50051"| NEX
```

---

## 3. Lifecycle Commands (Provision, Up, Status & Down)

### Provision & Launch
```bash
aryo scenario provision 28_cobot_iso13849_governor --up
# Or launch directly if already provisioned:
aryo scenario up 28_cobot_iso13849_governor
```

### Inspect Live Status & Telemetry
```bash
aryo matrix scenario status --name 28_cobot_iso13849_governor
aryo motion cobot-status
curl -s http://localhost:9443/api/v1/fleet/nodes | jq .
```

### Dismantle (Down)
```bash
aryo scenario down 28_cobot_iso13849_governor
```

---

## 4. Attack Testing, Audits & Compliance Reporting

### EtherCAT Clamping & Kinematic Audits
```bash
# 1. Run deterministic 100k-sample EtherCAT benchmark
aryo motion bench
# Expected: [aryo-motion] Mean Latency (100k EtherCAT frames): ~14.0 ns

# 2. Verify Non-IP Layer-2 EtherCAT joint surge rejection
aryo motion verify-ethercat
# Expected: [aryo-motion] EtherCAT Joint Surge: REJECT_ETHERCAT_JOINT_SURGE

# 3. Check motion air-gap latch status and execute lab surge harness
aryo motion airgap-status
aryo lab motion-ethercat-surge
```

### Compliance Reports & Production Blueprint
```bash
nexus-ctl report cmmc
nexus-ctl report scada
sentinel-ctl blueprint from-scenario 28_cobot_iso13849_governor \
  --site Cobot-Workcell-Bay28 --interface ens160 --af-xdp ZEROCOPY
```

---

## 5. Automated Verification Script Reference
* `/home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-motion/01_bench.sh`
* `/home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-motion/02_verify_ethercat.sh`
* `/home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-motion/06_airgap_status.sh`
* `/home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-motion/07_plugin_desc.sh`
* `/home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-motion/08_cobot_status.sh`
