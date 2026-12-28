# Full Local Artifact Pack Ledger (December 25, 2026)

* **Suite:** `aryorithm-full-local-artifact-pack`
* **Timestamp (UTC):** `2026-12-25T15:27:03Z`
* **Author:** Kamran Saberifard, Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran
* **Source JSON:** `/home/kami/sentinel-docs/temp/06_ops_and_reference/ecosystem_ledgers/full_local_artifact_pack_ledger_2026_12_25.json`
* **Summary:** `TOTAL=104 | PASS=104 | FAIL=0`

---

## 1. Live `sentinel-fs` `ObjectClass` Inventory

| ObjectClass | Sub-Path | Files | Bytes |
| :--- | :--- | ---: | ---: |
| `ARTIFACT_DOWNLOAD` | `artifacts/downloads` | 296 | 314731291 |
| `ARTIFACT_PCAP` | `artifacts/pcaps` | 20 | 9513300 |
| `BLUEPRINT_APPARATUS` | `blueprints/apparatus` | 12 | 1948 |
| `BLUEPRINT_HARDWARE` | `blueprints/hardware` | 28 | 36529 |
| `BLUEPRINT_TSN` | `blueprints/tsn` | 5 | 703 |
| `CONFIG` | `config` | 10 | 31081 |
| `MODEL_CALIBRATED` | `models/calibrated` | 37 | 14373747 |
| `MODEL_FORGE` | `models/forge/checkpoints` | 1 | 189 |
| `MODEL_REGISTRY` | `models/registry` | 6 | 197272201 |
| `PKI_CA` | `pki/ca` | 2 | 5277 |
| `PKI_CERTS` | `pki/certs` | 11 | 13928 |
| `PKI_TPM` | `pki/tpm` | 0 | 0 |
| `RUNTIME_LOCK` | `runtime/locks` | 0 | 0 |
| `RUNTIME_SOCKET` | `runtime/sockets` | 0 | 0 |
| `SCENARIO_CATALOG` | `scenarios/catalog` | 1062 | 1744016857 |
| `SCENARIO_SNAPSHOT` | `scenarios/snapshots` | 1 | 167 |
| `SCENARIO_WORKSPACE` | `scenarios/workspaces` | 0 | 0 |
| `SLAB_BENCHMARK` | `slab/benchmarks` | 3 | 1994 |
| `SLAB_EXPERIMENT` | `slab/experiments` | 27 | 25760 |
| `SLAB_TRAJECTORY` | `slab/trajectories` | 27 | 43544 |
| `SPKG_CACHE` | `spkg/cache` | 20 | 26960 |
| `SPKG_INSTALLED` | `spkg/installed` | 59 | 37373 |
| `SPKG_STAGING` | `spkg/staging` | 56 | 36592 |
| **TOTAL** | **`23` directories** | **1683** | **2280169441** |

---

## 2. Cryptographic & Structural Verification Checks (`104` Total)

| # | Check Name | Status | Detail |
| ---: | :--- | :---: | :--- |
| 1 | `spkg_schema_valid` | **PASS** | /home/kami/sentinel-fs/schemas/spkg.schema.json |
| 2 | `ed25519_keygen_0600` | **PASS** | rc=0 mode=0o600 |
| 3 | `spkg:ics_modbus_fc05_fc0f_vaccine` | **PASS** | pack=0 verify=0 tamper_rejected=True |
| 4 | `spkg:ics_s7comm_cpu_stop_vaccine` | **PASS** | pack=0 verify=0 tamper_rejected=True |
| 5 | `spkg:ics_dnp3_cold_restart_vaccine` | **PASS** | pack=0 verify=0 tamper_rejected=True |
| 6 | `spkg:net_goose_replay_vaccine` | **PASS** | pack=0 verify=0 tamper_rejected=True |
| 7 | `spkg:net_tcp_syn_flood_vaccine` | **PASS** | pack=0 verify=0 tamper_rejected=True |
| 8 | `spkg:net_rapid_reset_http2_vaccine` | **PASS** | pack=0 verify=0 tamper_rejected=True |
| 9 | `spkg:ccsds_apid_spoof_vaccine` | **PASS** | pack=0 verify=0 tamper_rejected=True |
| 10 | `spkg:motion_ethercat_wkc_vaccine` | **PASS** | pack=0 verify=0 tamper_rejected=True |
| 11 | `spkg:motion_canfd_arb_flood_vaccine` | **PASS** | pack=0 verify=0 tamper_rejected=True |
| 12 | `spkg:vision_gige_malformed_vaccine` | **PASS** | pack=0 verify=0 tamper_rejected=True |
| 13 | `spkg:waf_log4j_jndi_hotrule` | **PASS** | pack=0 verify=0 tamper_rejected=True |
| 14 | `spkg:waf_shellshock_hotrule` | **PASS** | pack=0 verify=0 tamper_rejected=True |
| 15 | `spkg:waf_cwe22_traversal_hotrule` | **PASS** | pack=0 verify=0 tamper_rejected=True |
| 16 | `spkg:med_dicom_phi_leak_hotrule` | **PASS** | pack=0 verify=0 tamper_rejected=True |
| 17 | `spkg:med_hl7_msh_guard_hotrule` | **PASS** | pack=0 verify=0 tamper_rejected=True |
| 18 | `spkg:mar_nmea_ais_checksum_hotrule` | **PASS** | pack=0 verify=0 tamper_rejected=True |
| 19 | `spkg:fin_itch_fatfinger_hotrule` | **PASS** | pack=0 verify=0 tamper_rejected=True |
| 20 | `spkg:tel_oran_e2sm_ric_hotrule` | **PASS** | pack=0 verify=0 tamper_rejected=True |
| 21 | `spkg:aer_mavlink_mode_hotrule` | **PASS** | pack=0 verify=0 tamper_rejected=True |
| 22 | `spkg:aer_stanag_4586_hotrule` | **PASS** | pack=0 verify=0 tamper_rejected=True |
| 23 | `spkg:wasm_s7comm_guard` | **PASS** | pack=0 verify=0 tamper_rejected=True |
| 24 | `spkg:wasm_dicom_guard` | **PASS** | pack=0 verify=0 tamper_rejected=True |
| 25 | `spkg:ics_hvdc_ae_ota` | **PASS** | pack=0 verify=0 tamper_rejected=True |
| 26 | `spkg:ccsds_orbital_ae_ota` | **PASS** | pack=0 verify=0 tamper_rejected=True |
| 27 | `spkg:net_upf_gtpu_ae_ota` | **PASS** | pack=0 verify=0 tamper_rejected=True |
| 28 | `spkg:motion_agv_ae_ota` | **PASS** | pack=0 verify=0 tamper_rejected=True |
| 29 | `spkg:ics_lng_sis_ae_ota` | **PASS** | pack=0 verify=0 tamper_rejected=True |
| 30 | `spkg:net_rtgs_pqc_ae_ota` | **PASS** | pack=0 verify=0 tamper_rejected=True |
| 31 | `spkg:ics_bess_thermal_cbf` | **PASS** | pack=0 verify=0 tamper_rejected=True |
| 32 | `spkg:ics_nuclear_rod_cbf` | **PASS** | pack=0 verify=0 tamper_rejected=True |
| 33 | `spkg:ics_water_dosing_cbf` | **PASS** | pack=0 verify=0 tamper_rejected=True |
| 34 | `spkg:ics_lng_compressor_cbf` | **PASS** | pack=0 verify=0 tamper_rejected=True |
| 35 | `spkg:motion_cobot_iso13849_cbf` | **PASS** | pack=0 verify=0 tamper_rejected=True |
| 36 | `spkg:motion_surgical_clamp_cbf` | **PASS** | pack=0 verify=0 tamper_rejected=True |
| 37 | `spkg:aer_uav_swarm_sep_cbf` | **PASS** | pack=0 verify=0 tamper_rejected=True |
| 38 | `spkg:aer_cislunar_orbit_cbf` | **PASS** | pack=0 verify=0 tamper_rejected=True |
| 39 | `spkg:ics_synchrophasor_ui` | **PASS** | pack=0 verify=0 tamper_rejected=True |
| 40 | `spkg:net_upf_slicing_ui` | **PASS** | pack=0 verify=0 tamper_rejected=True |
| 41 | `spkg:motion_kinematics_ui` | **PASS** | pack=0 verify=0 tamper_rejected=True |
| 42 | `spkg:vision_cleanroom_ui` | **PASS** | pack=0 verify=0 tamper_rejected=True |
| 43 | `spkg:pqc_shamir_custody_ui` | **PASS** | pack=0 verify=0 tamper_rejected=True |
| 44 | `spkg:ics_guard_release_manifest` | **PASS** | pack=0 verify=0 tamper_rejected=True |
| 45 | `spkg:net_guard_release_manifest` | **PASS** | pack=0 verify=0 tamper_rejected=True |
| 46 | `spkg:motion_guard_release_manifest` | **PASS** | pack=0 verify=0 tamper_rejected=True |
| 47 | `splugin:native_custom_dissector.splugin` | **PASS** | pack=0 verify=0 tamper_rc=1 |
| 48 | `splugin:wasm_custom_dissector.splugin` | **PASS** | pack=0 verify=0 tamper_rc=1 |
| 49 | `rk4_slab:P12` | **PASS** | rk4_p12_closed_loop.slab bytes=3072 |
| 50 | `rk4_slab:P15` | **PASS** | rk4_p15_closed_loop.slab bytes=3072 |
| 51 | `rk4_slab:P24` | **PASS** | rk4_p24_closed_loop.slab bytes=3072 |
| 52 | `rk4_slab:P25` | **PASS** | rk4_p25_closed_loop.slab bytes=3072 |
| 53 | `rk4_slab:P31` | **PASS** | rk4_p31_closed_loop.slab bytes=3072 |
| 54 | `rk4_slab:P37` | **PASS** | rk4_p37_closed_loop.slab bytes=3072 |
| 55 | `rk4_slab:P40` | **PASS** | rk4_p40_closed_loop.slab bytes=3072 |
| 56 | `rk4_slab:P41` | **PASS** | rk4_p41_closed_loop.slab bytes=3072 |
| 57 | `rk4_slab:P48` | **PASS** | rk4_p48_closed_loop.slab bytes=3072 |
| 58 | `rk4_slab:P74` | **PASS** | rk4_p74_closed_loop.slab bytes=3072 |
| 59 | `rk4_slab:P89` | **PASS** | rk4_p89_closed_loop.slab bytes=3072 |
| 60 | `rk4_slab:P92` | **PASS** | rk4_p92_closed_loop.slab bytes=3072 |
| 61 | `exp_slab:79_hvdc_converter_station_grid_guard` | **PASS** | bytes=1536 |
| 62 | `exp_slab:80_leo_cislunar_relay_constellation` | **PASS** | bytes=1536 |
| 63 | `exp_slab:81_sovereign_ixp_5g_core_backbone` | **PASS** | bytes=1536 |
| 64 | `exp_slab:82_autonomous_port_gantry_agv_fleet` | **PASS** | bytes=1536 |
| 65 | `exp_slab:83_semiconductor_euv_fab_wafer_inspect` | **PASS** | bytes=1536 |
| 66 | `exp_slab:84_intercontinental_multi_utility_grid` | **PASS** | bytes=1536 |
| 67 | `exp_slab:85_geothermal_microgrid_fault_storm` | **PASS** | bytes=1536 |
| 68 | `exp_slab:86_telecom_ransom_worm_active_honeynet` | **PASS** | bytes=1536 |
| 69 | `exp_slab:87_lng_liquefaction_compressor_safety` | **PASS** | bytes=1536 |
| 70 | `exp_slab:88_central_bank_pqc_settlement_mesh` | **PASS** | bytes=1536 |
| 71 | `exp_slab:89_grid_blackstart_shamir_key_vault` | **PASS** | bytes=1536 |
| 72 | `exp_slab:90_pharma_cleanroom_ai_copilot_soc` | **PASS** | bytes=1536 |
| 73 | `spcap:cart_ca00u_valid_and_veto` | **PASS** | bytes=316 |
| 74 | `spcap:hvdc_0x0031` | **PASS** | bytes=284 |
| 75 | `spcap:sync_0x0041` | **PASS** | bytes=286 |
| 76 | `spcap:ccsds_50050` | **PASS** | bytes=280 |
| 77 | `spcap:ethercat_0x88a4` | **PASS** | bytes=256 |
| 78 | `spcap:goose_0x88b8` | **PASS** | bytes=255 |
| 79 | `spcap:canfd_bridge` | **PASS** | bytes=282 |
| 80 | `spcap:gige_vision_3956` | **PASS** | bytes=290 |
| 81 | `spcap:hl7_mllp_2575` | **PASS** | bytes=293 |
| 82 | `spcap:dicom_104` | **PASS** | bytes=285 |
| 83 | `spcap:nmea_ais_0183` | **PASS** | bytes=302 |
| 84 | `blueprint:bp_80_cislunar_ttc.blueprint` | **PASS** | written |
| 85 | `blueprint:bp_81_ixp_upf.blueprint` | **PASS** | written |
| 86 | `blueprint:bp_82_port_gantry.blueprint` | **PASS** | written |
| 87 | `blueprint:bp_83_euv_fab.blueprint` | **PASS** | written |
| 88 | `blueprint:bp_84_multi_utility.blueprint` | **PASS** | written |
| 89 | `blueprint:bp_85_geothermal.blueprint` | **PASS** | written |
| 90 | `blueprint:bp_86_telecom_honeynet.blueprint` | **PASS** | written |
| 91 | `blueprint:bp_87_lng_cryo.blueprint` | **PASS** | written |
| 92 | `blueprint:bp_88_rtgs_pqc.blueprint` | **PASS** | written |
| 93 | `blueprint:bp_89_blackstart_vault.blueprint` | **PASS** | written |
| 94 | `blueprint:bp_90_gmp_cleanroom.blueprint` | **PASS** | written |
| 95 | `tsn:tsn_ieee_802_1qbv_tas.blueprint` | **PASS** | written |
| 96 | `tsn:tsn_ieee_802_1as_ptp.blueprint` | **PASS** | written |
| 97 | `tsn:tsn_profinet_irt_cycle.blueprint` | **PASS** | written |
| 98 | `tsn:tsn_iec61850_sv_0x88ba.blueprint` | **PASS** | written |
| 99 | `aryopack:aerospace_space` | **PASS** | files=6 bytes=1575 sha256=5c817cafbcd0 |
| 100 | `aryopack:energy_grid` | **PASS** | files=12 bytes=2553 sha256=537e06bf3a38 |
| 101 | `aryopack:financial_rtgs` | **PASS** | files=3 bytes=1076 sha256=64f0b0d55b9e |
| 102 | `aryopack:maritime_robotics` | **PASS** | files=8 bytes=1943 sha256=c449261ea75a |
| 103 | `aryopack:semiconductor_pharma` | **PASS** | files=5 bytes=1444 sha256=eaa763cd7633 |
| 104 | `aryopack:telecom_5g` | **PASS** | files=10 bytes=2208 sha256=c0e3877428ed |
