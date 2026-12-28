# Aryorithm / Blackbox Sentinel — Master Ecosystem Artifact Catalog (Create & Download Plan)

* **Author & Chief Systems Architect:** Kamran Saberifard
* **Affiliation:** Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran
* **Date:** December 25, 2026
* **Storage Advisory:** Last observed `/dev/sda2` = `3.5G` free (`97%` used). Prioritize lightweight `[CREATE LOCALLY]` items first; defer large `[DOWNLOAD]` datasets/weights until virtual disk expansion.
* **Status Tags:** `[EXISTS]` verified on disk | `[CREATE LOCALLY]` synthesize with existing toolchain | `[DOWNLOAD]` free/academic external source | `[DEFERRED]` user-deferred (e.g., `INF-03` Hugging Face) | `[HARDWARE / L4]` physical device required, cannot be downloaded.

---

## 1. `.spkg` Signed Distribution Packages (`ARYOSPKG`, 4-Way Merkle + Ed25519)
**Location:** `~/.sentinel/spkg/{staging,installed,cache}/` | **Tool:** `/usr/local/bin/sentinel-artifact pack-raw|verify` | **Schema:** `/home/kami/sentinel-fs/schemas/spkg.schema.json`

### A. `ebpf_vaccine` (Q16.16 / XDP Zero-Day Reflex Rules — `P03/F15`)
1. `[EXISTS]` `ics_iec104_breaker_vaccine.spkg` — IEC-104 COT=6 spurious breaker trip
2. `[EXISTS]` `net_gtpu_slice_hop_vaccine.spkg` — 5G UPF GTP-U TEID slice-hopping flood
3. `[CREATE LOCALLY]` `ics_modbus_fc05_fc0f_vaccine.spkg` — unauthorized Modbus coil/register override
4. `[CREATE LOCALLY]` `ics_s7comm_cpu_stop_vaccine.spkg` — Siemens S7comm CPU_STOP / PLC reset
5. `[CREATE LOCALLY]` `ics_dnp3_cold_restart_vaccine.spkg` — DNP3 unsolicited cold-restart/direct-operate
6. `[CREATE LOCALLY]` `net_goose_replay_vaccine.spkg` — IEC 61850 L2 GOOSE `0x88B8` stNum/sqNum spoof
7. `[CREATE LOCALLY]` `net_tcp_syn_flood_vaccine.spkg` — high-rate SYN flood drop filter
8. `[CREATE LOCALLY]` `net_rapid_reset_http2_vaccine.spkg` — CVE-2023-44487 HTTP/2 RST_STREAM burst
9. `[CREATE LOCALLY]` `ccsds_apid_spoof_vaccine.spkg` — unauthorized CCSDS 133 APID command filter
10. `[CREATE LOCALLY]` `motion_ethercat_wkc_vaccine.spkg` — EtherCAT `0x88A4` working-counter tamper
11. `[CREATE LOCALLY]` `motion_canfd_arb_flood_vaccine.spkg` — SocketCAN CAN-FD arbitration-ID flood
12. `[CREATE LOCALLY]` `vision_gige_malformed_vaccine.spkg` — GigE Vision `:3956` packet injection

### B. `hot_rule` (LuaJIT Tier-2 & Rust Wasm3 Tier-1 Rules)
13. `[EXISTS]` `ics_modbus_coil_hotfix.spkg` — LuaJIT Modbus coil-write guard
14. `[EXISTS]` `net_dns_dga_entropy_rule.spkg` — DNS tunneling Shannon-entropy guard
15. `[CREATE LOCALLY]` `waf_log4j_jndi_hotrule.spkg` — Log4j `${jndi:` obfuscation guard
16. `[CREATE LOCALLY]` `waf_shellshock_hotrule.spkg` — Bash `() { :;};` HTTP header rule
17. `[CREATE LOCALLY]` `waf_cwe22_traversal_hotrule.spkg` — double-encoded `%252e%252e` path-traversal rule
18. `[CREATE LOCALLY]` `med_dicom_phi_leak_hotrule.spkg` — DICOM `(0010,0010)`/`(0010,0020)` PHI guard
19. `[CREATE LOCALLY]` `med_hl7_msh_guard_hotrule.spkg` — HL7 v2 `MSH|^~\&|` framing rule
20. `[CREATE LOCALLY]` `mar_nmea_ais_checksum_hotrule.spkg` — NMEA-0183 / `!AIVDM` XOR checksum rule
21. `[CREATE LOCALLY]` `fin_itch_fatfinger_hotrule.spkg` — NASDAQ ITCH pre-trade risk limit rule
22. `[CREATE LOCALLY]` `tel_oran_e2sm_ric_hotrule.spkg` — O-RAN near-RT RIC xApp conflict guard
23. `[CREATE LOCALLY]` `aer_mavlink_mode_hotrule.spkg` — MAVLink `SET_MODE` / `RTL_OVERRIDE` guard
24. `[CREATE LOCALLY]` `aer_stanag_4586_hotrule.spkg` — STANAG 4586 CUCS takeover guard
25. `[CREATE LOCALLY]` `wasm_s7comm_guard.spkg` — compiled Rust `no_std` Wasm3 S7comm dissector
26. `[CREATE LOCALLY]` `wasm_dicom_guard.spkg` — compiled Rust `no_std` Wasm3 DICOM PHI guard

### C. `onnx_model` (Signed Model-Update Envelopes)
27. `[EXISTS]` `core_prompt_guard_onnx_meta.spkg` — AI TRiSM prompt-injection metadata envelope
28. `[EXISTS]` `vision_wafer_defect_onnx_meta.spkg` — EUV wafer inspection model metadata envelope
29. `[CREATE LOCALLY]` `ics_hvdc_ae_ota.spkg` — signed OTA wrapper for `hvdc_converter_ae.onnx`
30. `[CREATE LOCALLY]` `ccsds_orbital_ae_ota.spkg` — signed OTA wrapper for `cislunar_ccsds_ae.onnx`
31. `[CREATE LOCALLY]` `net_upf_gtpu_ae_ota.spkg` — signed OTA wrapper for `ixp_backbone_ae.onnx`
32. `[CREATE LOCALLY]` `motion_agv_ae_ota.spkg` — signed OTA wrapper for `port_gantry_ae.onnx`
33. `[CREATE LOCALLY]` `ics_lng_sis_ae_ota.spkg` — signed OTA wrapper for `lng_cbf_ae.onnx`
34. `[CREATE LOCALLY]` `net_rtgs_pqc_ae_ota.spkg` — signed OTA wrapper for `rtgs_pqc_ae.onnx`

### D. `cbf_policy` (Site-Specific Safety-Barrier Envelopes & `P02` Certificates)
35. `[EXISTS]` `ics_hvdc_p02_cbf_envelope.spkg` — 500 kV HVDC `P02` analytical CBF certificate
36. `[EXISTS]` `motion_agv_nagumo_cbf_limits.spkg` — port AGV Nagumo velocity/torque limits
37. `[CREATE LOCALLY]` `ics_bess_thermal_cbf.spkg` — BESS runaway thermal barrier (`P37`/`P74`)
38. `[CREATE LOCALLY]` `ics_nuclear_rod_cbf.spkg` — reactor control-rod insertion envelope (`P31`)
39. `[CREATE LOCALLY]` `ics_water_dosing_cbf.spkg` — drinking-water chlorine/pH dosing bounds
40. `[CREATE LOCALLY]` `ics_lng_compressor_cbf.spkg` — cryogenic compressor surge/pressure barrier
41. `[CREATE LOCALLY]` `motion_cobot_iso13849_cbf.spkg` — collaborative robot force/speed clamp (`P25`)
42. `[CREATE LOCALLY]` `motion_surgical_clamp_cbf.spkg` — surgical arm virtual-fixture boundary (`P89`)
43. `[CREATE LOCALLY]` `aer_uav_swarm_sep_cbf.spkg` — multi-UAV collision-avoidance separation (`P24`)
44. `[CREATE LOCALLY]` `aer_cislunar_orbit_cbf.spkg` — attitude/orbital corridor limits (`P40`)

### E. `ui_plugin` (`sentinel-nexus` Micro-Frontend Panels)
45. `[EXISTS]` `nexus_option_a_topology_ui.spkg` — Option A consolidated architecture panel
46. `[EXISTS]` `ccsds_constellation_panel_ui.spkg` — LEO/cislunar relay constellation panel
47. `[CREATE LOCALLY]` `ics_synchrophasor_ui.spkg` — PMU phasor & HVDC breaker panel
48. `[CREATE LOCALLY]` `net_upf_slicing_ui.spkg` — 5G UPF TEID slice-isolation panel
49. `[CREATE LOCALLY]` `motion_kinematics_ui.spkg` — EtherCAT/CAN-FD torque-envelope panel
50. `[CREATE LOCALLY]` `vision_cleanroom_ui.spkg` — air-gapped wafer/RTSP inspection panel
51. `[CREATE LOCALLY]` `pqc_shamir_custody_ui.spkg` — `P04`/`P45` attestation & vault status panel

### F. `cartridge_release` (Signed Release Wrappers for the 5 Flagship `.so` Cartridges)
52. `[EXISTS]` `ccsds_guard_release_manifest.spkg`
53. `[EXISTS]` `vision_guard_release_manifest.spkg`
54. `[CREATE LOCALLY]` `ics_guard_release_manifest.spkg`
55. `[CREATE LOCALLY]` `net_guard_release_manifest.spkg`
56. `[CREATE LOCALLY]` `motion_guard_release_manifest.spkg`

---

## 2. `.splugin` Signed Plugin Containers (`ARYOSPL1`)
**Location:** `~/.sentinel/spkg/installed/` | **Tool:** `/usr/local/bin/sentinel-plugin-pack` (`0600` Ed25519 keygen)
57. `[EXISTS]` `proof_lua_guard.splugin` — Tier-2 LuaJIT proof container
58. `[CREATE LOCALLY]` `native_custom_dissector.splugin` — Tier-0 C++20 ABI example container
59. `[CREATE LOCALLY]` `wasm_custom_dissector.splugin` — Tier-1 Rust Wasm3 example container

---

## 3. `.slab` Zero-Copy Binary Telemetry Vaults (`0x534C4142`)
**Location:** `~/.sentinel/slab/{experiments,benchmarks,trajectories}/` | **Tool:** `/usr/local/bin/sentinel-artifact slab convert|verify`
60. `[EXISTS]` `experiments/exp_option_a_hvdc_proof.slab` (`1152` B)
61. `[EXISTS]` `benchmarks/bench_option_a_century_proof.slab` (`1152` B)
62. `[EXISTS]` `trajectories/traj_option_a_rk4_proof.slab` (`1152` B)
63. `[CREATE LOCALLY]` `experiments/` — full labeled vaults for Scenarios `79–90` (HVDC, cislunar, IXP 5G, port AGV, EUV fab, multi-utility, geothermal storm, telecom worm, LNG SIS, central-bank RTGS, black-start, pharma GMP)
64. `[CREATE LOCALLY]` `trajectories/` — one `.slab` trajectory per coupled RK4 twin (`P12, P15, P24, P25, P31, P37, P40, P41, P48, P74, P89, P92` — `12` files)
65. `[CREATE LOCALLY]` `benchmarks/` — `Sentinel-50-CPS` cross-check `.slab` index & Century 1M-frame soak summary

---

## 4. `.pcap` & Signed `.spcap` Packet Captures
**Location:** `~/.sentinel/artifacts/pcaps/` & `/home/kami/sentinel-matrix/configs/pcaps/`
66. `[EXISTS]` `proof_signed_capture_01.spcap` & `proof_signed_capture_02.spcap` (`276` B each) + `7` existing `.pcap` files in `~/.sentinel/artifacts/pcaps/`
67. `[CREATE LOCALLY]` Signed `.spcap` captures for **protocols missing real wire traces**: `CART 0xCA00U` (valid + malformed veto), `HVDC` (`0x0031`), `SYNC` (`0x0041`), `CCSDS` (`:50050`), `EtherCAT` (`0x88A4`), `GOOSE` (`0x88B8`), `CAN-FD` frame-bridge, `GigE Vision` (`:3956`), `HL7 MLLP` (`:2575`), `DICOM` (`:104`), `NMEA-0183` / `!AIVDM`
68. `[DOWNLOAD]` Public free ICS/OT PCAP collections (Modbus, IEC-104, DNP3, S7comm, BACnet, EtherNet/IP, PROFINET — e.g., ICS-pcap repositories)
69. `[DOWNLOAD]` Public telecom/5G free5GC GTP-U (`:2152`) & HTTP/2 Rapid-Reset captures
70. `[DOWNLOAD]` Public Wireshark sample captures (PTP IEEE 1588, TLS 1.3/JA3, DNS tunneling, RTSP/ONVIF)

---

## 5. `.csv` & `.npz` Research / Forge Training Datasets
**Location:** `~/.sentinel/artifacts/downloads/` & `/home/kami/sentinel-matrix/shared/datasets/`
71. `[EXISTS]` `570+` physical sensor catalog (`sentinel-matrix/catalogs/sensor_master_matrix_570.csv`) + Forge datasets
72. `[CREATE LOCALLY]` Clean CSV exports mirroring each Scenario `79–90` + `12` RK4 twins for `xinfer-forge` drift retraining
73. `[DOWNLOAD]` Public industrial CPS benchmarks (academic access): SWaT / WADI (water), HAI (power/boiler/turbine), BATADAL (water distribution), Tennessee Eastman Process (chemical)
74. `[DOWNLOAD]` Public network intrusion & AI security benchmarks: CIC-IDS, UNSW-NB15, CTU-13, benign/adversarial prompt-injection evaluation corpora (defer Hugging Face pulls until authorized)
75. `[DOWNLOAD]` Public aerospace/energy/battery datasets: NASA battery thermal runaway, NASA C-MAPSS turbofan degradation, IEEE synchrophasor test cases

---

## 6. `.onnx` (+ `.onnx.data`) AI Model Artifacts
**Location:** `~/.sentinel/models/{registry,calibrated,forge/checkpoints}/`
76. `[EXISTS]` `model.onnx` (`705M`, offline prompt-injection transformer), `network_threat_int8.onnx`, `power_quality_anomaly.onnx`, `vibration_spectral_ae.onnx`, `lidar_spatial_detector.onnx`, `thermal_anomaly_vision.onnx`, `squeezenet1.1-7.onnx`, plus `144` workbench `.onnx` models and `checkpoint_trism_offline_ref.manifest.json`
77. `[CREATE LOCALLY]` `11` lightweight domain `L3` INT8 autoencoders/classifiers (`< 1 MB` each) matching Scenarios `79–89`: `hvdc_converter_ae.onnx`, `cislunar_ccsds_ae.onnx`, `ixp_backbone_ae.onnx`, `port_gantry_ae.onnx`, `euv_wafer_ae.onnx`, `multi_utility_ae.onnx`, `geothermal_f1_f14_ae.onnx`, `telecom_vaccine_ae.onnx`, `lng_cbf_ae.onnx`, `rtgs_pqc_ae.onnx`, `blackstart_vault_ae.onnx`
78. `[CREATE LOCALLY]` Scoped per-pillar `L3` ONNX models for high-priority `L2+RK4` pillars (`P12, P15, P24, P25, P31, P37, P40, P41, P48, P74, P89, P92`)
79. `[DOWNLOAD]` Lightweight public ONNX / OpenVINO vision & edge models (only after disk expansion: e.g., MobileNetV2-INT8, YOLOX-Nano, EfficientNet-Lite, anomaly baselines)
80. `[DEFERRED — INF-03]` Offline INT4 SLM copilot weights (`provision_copilot_slm_int4.py`; requires disk headroom > `3.5G` and explicit authorization before touching Hugging Face)

---

## 7. `.blueprint` Hardware, Apparatus & TSN DAGs
**Location:** `~/.sentinel/blueprints/{hardware,apparatus,tsn}/`
81. `[EXISTS]` `28` hardware blueprints in `blueprints/hardware/` + `bp_hvdc_option_a_apparatus.blueprint` + `bp_ethercat_tsn_profile.blueprint`
82. `[CREATE LOCALLY]` Apparatus blueprints for Scenarios `80–90` (`cislunar_ttc`, `ixp_upf`, `port_gantry`, `euv_fab`, `multi_utility`, `geothermal`, `telecom_honeynet`, `lng_cryo`, `rtgs_pqc`, `blackstart_vault`, `gmp_cleanroom`)
83. `[CREATE LOCALLY]` TSN schedules (`IEEE 802.1Qbv` gate-control lists, `802.1AS` PTP profiles, PROFINET IRT, IEC 61850 Sampled Values `0x88BA`)

---

## 8. `scenario` Bundles (`scenario.yaml` + `manifest.json` + `.tar.gz`)
**Location:** `~/.sentinel/scenarios/{catalog,workspaces,snapshots}/`
84. `[EXISTS]` `01–50` turnkey recipes, `51–78` enhanced DL twins, `79–90` real-world Option A Docker suite (`12/12`, `104/104`, `36/36`), and `snapshot_option_a_79_90_2026_12_25.json`
85. `[CREATE LOCALLY]` Refreshed `:ro` Option A mount snapshots migrating legacy `01–78` (isolated `15051/19443/19444`, fixed `nexus.host` IPs)
86. `[CREATE LOCALLY]` Track #3 multi-VM federated scenarios (`91+` spanning `VM-2 10.50.0.20`, `VM-3 10.50.0.30`, `VM-4 10.50.0.40`)

---

## 9. `.aryopack` Full-Host Portability Bundles & Qualification Dossiers
**Location:** `~/.sentinel/artifacts/downloads/` & `/home/kami/sentinel-cps-qual-v3/`
87. `[EXISTS]` `aryorithm_proof_bundle_2026_12_25.aryopack` (`2963` B, `sha256=94c5d166e993fb36...`) + `Sentinel-CPS-Qual v3.0` (`50/50`, `24/24` SHA-256 sealed)
88. `[CREATE LOCALLY]` Per-sector offline `.aryopack` deployment kits (`energy_grid`, `aerospace_space`, `telecom_5g`, `maritime_robotics`, `semiconductor_pharma`, `financial_rtgs`)
89. `[DEFERRED — Track #4]` `Sentinel-CPS-Qual v4.0` & `Sentinel-78-CPS` academic benchmark archive

---

## 10. `.pshard` (`P45`), PKI / PQC Keys, Configs & Hardware-Only `L4` Artifacts
**Location:** `~/.sentinel/pki/{ca,certs,tpm}/`, `~/.sentinel/config/`, offline vault media
90. `[EXISTS]` Root CA (`CN=Matrix-Root-CA`), `9` certs in `pki/certs/` (incl. `proof_catalog_ed25519_public.pem`), `10` config files in `config/`
91. `[CREATE LOCALLY]` Per-site hybrid PQC certs (`X25519+ML-KEM-1024`, `ED25519+ML-DSA-65` via OpenSSL `3.5.5`), dedicated `0600` Ed25519 signing keys for `evidence_locker`, `P45` `(2,3)` & `(3,5)` threshold `.pshard` recovery sets (stored offline, never inside `.spkg`/`.aryopack`), and `0600` AD/identity map + RBAC configs
92. `[HARDWARE / L4]` Physical TPM 2.0 quotes (`pki/tpm`), BlueField-3/IPU SmartNIC offload binaries, Intel TDX / AMD SEV-SNP attestation reports, QKD-014 optical link keys, and physical PLC/nuclear/fusion/spacecraft HIL captures (cannot be downloaded; absent on local VM)
