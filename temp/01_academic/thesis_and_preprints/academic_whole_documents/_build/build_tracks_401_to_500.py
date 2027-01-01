#!/usr/bin/env python3
"""
Generates Wave-7 Master Expansion Catalog (Tracks 401-500, completing 500 unique tracks!):
  16_tracks_401_to_500_science_bio_industry_future.{md,pdf}
Reuses compile_pdf() from build_100_and_20_pdfs.py. Zero external dependencies.
Pre-Incorporation compliant (Mehr Astan University; zero B.V. entity).
"""
from pathlib import Path
import sys

AWD = Path("/home/kami/sentinel-docs/temp/01_academic/thesis_and_preprints/academic_whole_documents")
BUILD = AWD / "_build"
sys.path.insert(0, str(BUILD))

from build_100_and_20_pdfs import compile_pdf

DOMAINS = [
    ("Domain D51: Proteomics, Drug Discovery, Pharmacology & Clinical Trials", [
        ("401", "Protein-Structure File (PDB / mmCIF) Zero-Copy Parser Hardening", "VM + Open RCSB PDB Files + libFuzzer", "Preventing Buffer Overflows in Computational-Biology Structural Viewers via Sanitizer-Verified Pre-Parsers", "Dict-guided Clang 21 libFuzzer + CBMC header/coordinate bounds on PDB/mmCIF.", "Bioinformatics (USD 0 Hybrid) / JISA"),
        ("402", "Clinical-Trial EDC Telemetry Tamper-Evident Audit Vaults", "VM + Synthetic CDISC/EDC Streams", "Guaranteeing Regulatory Data Integrity in Decentralized Clinical Trials Using Post-Quantum Signed Event Ledgers", "Hash-chained ML-DSA audit receipts + statistical entry-anomaly alerts.", "J. Biomed. Inform. / JISA (USD 0)"),
        ("403", "Adverse-Drug-Event Pharmacovigilance Conformal Signal Triage", "VM + Open FAERS/Tabular Sets", "Suppressing Spurious Drug-Safety Signals While Bounding Missed-Event Risk via Split-Conformal Calibration", "Paper B v2 calibration + adaptive threshold checks across quarterly reporting shifts.", "J. Biomed. Inform. / IJIMAI (USD 0)"),
        ("404", "Automated Microfluidic Chemical-Synthesis Safety CBFs", "VM + Reaction Thermal ODE Sim", "Preventing Exothermic Runaway in Automated Benchtop Synthesis Controllers Using Verified Control Barrier Functions", "Adapt ics-guard u1/u3 cooling ODE + Z3 QF_NRA safe-temperature proof.", "Control Eng. Practice / IJCIP (USD 0)"),
        ("405", "Hospital Pharmacy Dispensing-Robot Command Validation", "VM + Synthetic Dispensing Bus", "Deterministic Barcode/Dosage Bounds and Replay Rejection for Automated Medication-Packaging Robotics", "Bounded protocol validator + Z3 double-dispense prevention proof.", "IJCIP / J. Biomed. Inform. (USD 0)"),
    ]),
    ("Domain D52: Dental, Ophthalmic, Orthopedic & Specialty Clinical Tech", [
        ("406", "Dental CBCT / Intraoral 3D-Scanner Stream Hardening", "VM + Synthetic Mesh/DICOM Streams", "Zero-Disk Volatile Privacy and Bounded STL/DICOM Parsing for Digital Dentistry Gateways", "Combine vision-guard RAM zeroization + libFuzzer on scanner mesh/image decoders.", "MICPRO / J. Biomed. Inform. (USD 0)"),
        ("407", "Ophthalmic OCT Retinal-Scan Integrity & Adversarial Screening", "VM + Open OCT Image Corpora", "Detecting Synthetic Manipulation and Compression Corruption in Automated Retinal Disease Screening", "Lightweight ONNX integrity head + conformal abstention on borderline scans.", "Biomed. Signal Proc. / IJIMAI (USD 0)"),
        ("408", "Multi-Drug Smart-Infusion Interaction Formal Safety Checker", "VM + Z3 4.13.3 + Synthetic Rules", "Pre-Actuation SMT Verification of Simultaneous IV-Pump Drug Compatibility and Cumulative Dose Ceilings", "Encode contraindication & cumulative rate bounds in Z3 QF_NRA; reject conflicts.", "J. Biomed. Inform. / IJCIP (USD 0)"),
        ("409", "Robotic Orthopedic-Drill Torque & Bone-Penetration CBFs", "VM + Force/Torque ODE Sim", "Adapting Sub-5 ns Torque/Jerk Envelopes to Protect Soft Tissue During Assisted Orthopedic Drilling", "Extend motion-guard Option A Clarke CBF + Z3 force-overshoot proofs.", "Control Eng. Practice / MICPRO (USD 0)"),
        ("410", "Hospital Sterilization / Autoclave Cycle-Integrity Telemetry", "VM + Thermal/Pressure ODE Sim", "Detecting Truncated or Spoofed Sterilization-Cycle Logs via Physics-Consistent Audit Vaults", "Check pressure-temp-time lethality ODE + ML-DSA signed cycle certificates.", "IJCIP / Reliability Eng. (USD 0)"),
    ]),
    ("Domain D53: Veterinary, Livestock, Aquaculture & One-Health Biosecurity", [
        ("411", "Automated Dairy Milking-Robot Kinematics & Animal-Safety CBFs", "VM + Kinematic Sim + Fieldbus", "Ensuring Safe Force, Vacuum, and Motion Envelopes on Autonomous Livestock Robotics", "Port motion-guard velocity/force CBFs + CAN-FD frame hardening.", "Computers & Electronics in Agric. (USD 0)"),
        ("412", "Smart Poultry & Barn Ventilation / Ammonia Safety Barriers", "VM + Thermal/Gas ODE Sim", "Preventing Heat-Stress and Toxic-Gas Disasters Caused by Spoofed Agricultural HVAC Controllers", "ICS-style semantic write limits + Z3 ventilation fail-safe proofs.", "IJCIP / Computers & Electronics in Agric."),
        ("413", "Aquaculture Dissolved-Oxygen, pH & Salinity Control Envelopes", "VM + Water-Quality ODE Sim", "Inline Fault-Containment Gates for Recirculating Aquaculture Systems Under Sensor Drift or Spoofing", "Separate benign bio-load drift from sensor faults (prop22 pattern) + O2 CBF.", "Computers & Electronics in Agric. / IJCIP"),
        ("414", "Livestock Implant / Ear-Tag RFID Replay & Cloning Detection", "VM + Synthetic EPC/RFID Logs", "Lightweight Replay-Window and Plausibility Verification for Farm Traceability Networks", "Adapt ccsds-guard replay checks + spatio-temporal herd-movement constraints.", "Computers & Electronics in Agric. / JISA"),
        ("415", "One-Health Zoonotic Field-Sensor Consensus Against Poisoning", "VM + Open Environmental/Health Series", "Byzantine-Tolerant Anomaly Aggregation Across Distributed Rural Animal-Health Monitoring Nodes", "Cross-station consistency + conformal false-alarm capping.", "IJIMAI / IJCIP (USD 0)"),
    ]),
    ("Domain D54: Cryogenics, Superconductors, Fusion & Particle-Physics Labs", [
        ("416", "Experimental Tokamak / Plasma Diagnostic-Feed Integrity", "VM + Open Fusion Diagnostic Traces", "High-Throughput Zero-Copy Validation of Real-Time Plasma-Control Sensor Streams", "std::span bounds checking + conformal sensor-dropout triage on public traces.", "JSA / Fusion Eng. & Design (USD 0 Hybrid)"),
        ("417", "Superconducting Helium-Plant Cryogenic Valve Safety CBFs", "VM + Cryogenic ODE Sim", "Extending Verified Heater/Valve Nagumo Projection to Large-Scale Cryogenic Distribution Loops", "Direct ics-guard u1/u3 fallback pattern + Z3 QF_NRA pressure/temp proofs.", "IJCIP / Control Eng. Practice (USD 0)"),
        ("418", "High-Current Magnet Power-Supply Ramp-Rate Interlocks", "VM + Synthetic Current/Voltage Feeds", "Deterministic Sub-Microsecond Ramp-Rate and Quench-Protection Barriers for Research Magnets", "Extend motion-guard accel/jerk CBFs to dI/dt safety bounds in C++20/Z3.", "JSA / MICPRO (USD 0)"),
        ("419", "EPICS Channel-Access / pvAccess Protocol Fuzzing & Hardening", "VM + Clang 21 libFuzzer + CBMC", "Zero-Allocation Dissectors for Scientific-Facility Control Protocols (EPICS) Against Parser Crashes", "Paper C v2 dict-guided fuzzing + CBMC length/array checks on synthetic frames.", "JSA / JISA (USD 0)"),
        ("420", "Beamline Radiation-Interlock State-Machine Formal Proofs", "VM + CBMC 6.6.0 + Z3 4.13.3", "Proving Fail-Safe Access-Door and Shutter Mutual Exclusion in Research-Lab Interlock Logic", "Encode interlock truth tables in Z3; prove beam-on with open door UNSAT.", "Formal Aspects / IJCIP (USD 0)"),
    ]),
    ("Domain D55: Chemical, Petrochemical, Process Safety & Refinery Systems", [
        ("421", "SIL-3 Safety-Instrumented System (SIS) Unauthorized-Write Guards", "VM + Synthetic SIS Frames + CBMC", "Non-Invasive External Protocol Gateways Enforcing Read-Only Policy on Safety-PLC Logic", "Adapt ics-guard protected-register proofs to SIS controller commands.", "IJCIP / Reliability Eng. (USD 0)"),
        ("422", "Flare-Stack Thermal, Flow & Back-Flash Control Barrier Functions", "VM + Process ODE Sim", "Inline Physical Barrier Verification Preventing Unsafe Flare-System Pressure and Steam Ratios", "RK4 process model + Z3 QF_NRA safe operating envelope.", "IJCIP / Process Safety (USD 0 Hybrid)"),
        ("423", "Distillation-Column Thermal-Runaway Prevention via Physics VAEs", "VM + Open TE-Process (Tennessee Eastman)", "Separating Feedstock-Composition Drift from Malicious Valve Manipulation on Tennessee Eastman", "Direct industrial benchmark transfer of prop22 + ics-guard.", "AEI / Process Safety / IJCIP (USD 0)"),
        ("424", "Fuel Tank-Farm Overfill & Valve-Lineup Mutual-Exclusion Proofs", "VM + CBMC 6.6.0 + Z3 4.13.3", "Formalizing Safe Tank-Transfer Interlocks and Overflow Cutoff Guards Against Logic Injection", "Z3 mass-balance & valve-conflict invariants + bounded telemetry checks.", "IJCIP / Reliability Eng. (USD 0)"),
        ("425", "Hazardous-Gas Pipeline Leak-Versus-Spoof Disentanglement", "VM + Acoustic/Pressure Wave Simulation", "Distinguishing Authentic Pipeline Pressure-Drop Leaks From Replayed or Spoofed SCADA Alarms", "Combine acoustic wave physics + replay window + conformal false-shutdown caps.", "IJCIP / AEI / Reliability Eng. (USD 0)"),
    ]),
    ("Domain D56: Food Processing, Beverage, Packaging & Hygiene Automation", [
        ("426", "Pasteurization Temperature-Time Lethality ODE Safety Barriers", "VM + Thermal ODE Sim", "Preventing Under-Pasteurization From Setpoint Manipulation via Deterministic Thermal-Dose CBFs", "Forward-integrate lethal-dose integral + Z3 safety floor proof.", "Food Control / IJCIP (USD 0 Hybrid)"),
        ("427", "Bottling & Filling-Line Conveyor / Vision Hygiene Interlocks", "VM + Synthetic PLC/Vision Streams", "Sub-10 ns Fieldbus and Optical-Inspection Gates for High-Speed Food Packaging Plants", "Pair motion-guard speed limits + vision-guard freeze/blinding checks.", "MICPRO / Food Control (USD 0)"),
        ("428", "Grain-Silo Moisture, CO2 & Dust-Explosion Sensor Integrity", "VM + Open/Synthetic Silo Time Series", "Detecting Frozen, Poisoned, or Spoofed Environmental Telemetry in Bulk Agricultural Storage", "Freeze/saturation rules + cross-sensor thermodynamic plausibility checks.", "IJCIP / Computers & Electronics in Agric."),
        ("429", "Industrial Baking & Drying-Oven Thermal-Safety Envelopes", "VM + Thermal ODE Sim", "Zero-Allocation Inline Safety Limits Protecting Industrial Ovens Against Heater-Runaway Writes", "Adapt ics-guard CbfSafetyGate to multi-zone oven safety constraints.", "IJCIP / Control Eng. Practice (USD 0)"),
        ("430", "Allergen Cross-Contact & Packaging-Label Vision Verification", "VM + Open Label/OCR Datasets", "Privacy-Preserving Zero-Disk Edge Screening for Automated Food-Allergen Label Compliance", "ONNX consistency checker + signed batch audit receipts + conformal abstention.", "Food Control / IJIMAI (USD 0)"),
    ]),
    ("Domain D57: Civil Aviation, Air-Traffic Management (ATM) & Airport Systems", [
        ("431", "ADS-B / Mode-S Multi-Station Kinematic Consistency Screening", "VM + OpenSky Network Archives", "Detecting Ghost-Aircraft Injection in Unauthenticated Civil ADS-B Feeds Without Radar Hardware", "Cross-check velocity/turn-rate/baro physics + conformal false-alert bounds.", "IJCIP / J. Air Transp. Manag. (USD 0)"),
        ("432", "ACARS / CPDLC Aviation Datalink Bounded Parser Hardening", "VM + Synthetic ARINC/CPDLC Messages", "Zero-Allocation Sanitizer-Fuzzed Dissectors for Text/Binary Civil Cockpit-Ground Messaging", "Clang 21 libFuzzer+ASan+UBSan + CBMC length-check proofs.", "JSA / JISA / Aerospace Sci. Tech. (USD 0)"),
        ("433", "SWIM (System Wide Information Management) XML/JSON Feed Guards", "VM + Synthetic FIXM/IWXXM Feeds", "Protecting Air-Traffic Information Exchanges Against Schema-Expansion Bombs and Poisoned Advisories", "Strict bounded XML/JSON streaming parser + signed source receipts.", "IJCIP / JISA (USD 0)"),
        ("434", "Airport Runway-Lighting & Stop-Bar PLC Safety Interlocks", "VM + Synthetic PLC/Fieldbus Frames", "Formal Mutual-Exclusion Proofs Preventing Conflicting Runway-Clearance Lighting Commands", "Z3 QF_BV interlock invariants + inline ics-guard style write protection.", "IJCIP / Reliability Eng. (USD 0)"),
        ("435", "Civil Aircraft Maintenance-Log Cryptographic Provenance", "VM + Synthetic MRO Records + OpenSSL", "Post-Quantum Tamper-Evident Digital Logbooks Detecting Unauthorized Part-Life Alterations", "Hash-chained ML-DSA maintenance receipts + monotonic flight-hour checks.", "J. Air Transp. Manag. / JISA (USD 0)"),
    ]),
    ("Domain D58: Heavy Construction, Bridges, Dams & Smart Geotechnical", [
        ("436", "Bridge Strain-Gauge Structural Drift vs. Telemetry Spoofing", "VM + Open SHM Bridge Datasets", "Separating Genuine Structural Fatigue and Thermal Expansion From Malicious Vibration-Sensor Injection", "Direct civil-engineering transfer of prop22 + open SHM benchmarks.", "AEI / Structural Health Monit. (USD 0)"),
        ("437", "Tower-Crane Anti-Tipping Load-Moment & Wind CBFs", "VM + Rigid-Body Mechanics Sim", "Deterministic Tip-Over Prevention Filters Hardening Wireless Crane Load-Moment Indicators", "Extend motion-guard torque/radius limits + wind-gust safety margin proof.", "Control Eng. Practice / Automation in Const."),
        ("438", "Earth-Dam Piezometer Seepage-Anomaly Anti-Poisoning Screening", "VM + Synthetic/Open Dam Telemetry", "Physics-Consistent Pore-Pressure Verification Distinguishing Seepage Hazards From Faulty Sensors", "Cross-borehole correlation + conformal alarm gating.", "IJCIP / AEI (USD 0)"),
        ("439", "Smart Concrete-Curing Maturity-Sensor Integrity Vaults", "VM + Thermal Hydration ODE Sim", "Preventing Premature Formwork Removal Caused by Manipulated Embedded Cure-Temperature Logs", "Arrhenius maturity ODE check + replay window + signed site receipts.", "Automation in Const. / IJCIP (USD 0)"),
        ("440", "High-Rise Scaffolding & Excavation Vibration Early Warnings", "VM + Synthetic Accelerometer Streams", "Low-Power Edge Anomaly Gating With Bounded False Alarms on Urban Construction Safety Nodes", "Calibrated ONNX spectral features + freeze/tamper detection.", "MICPRO / Automation in Const. (USD 0)"),
    ]),
    ("Domain D59: Mining, Tunneling & Underground Environmental Safety", [
        ("441", "Underground Methane / CO Ventilation-Fan Safety CBFs", "VM + Gas-Dispersion ODE Sim", "Preventing Unsafe Fan-Speed Reductions Under Malicious SCADA Writes in Deep Mines", "RK4 ventilation dilution ODE + Z3 safety-floor proof.", "IJCIP / Process Safety (USD 0)"),
        ("442", "Seismic Rockburst vs. Sensor-Fault Disentanglement", "VM + Open Microseismic Archives", "Separating Genuine Mining-Induced Rockbursts From Electronic Noise and Sensor Tampering", "Wavelet energy features + prop22-style disentanglement + conformal bounds.", "AEI / Computers & Geosciences (USD 0)"),
        ("443", "Autonomous Drilling-Rig Pressure & Stability Interlocks", "VM + Kinematic/Hydraulic Sim", "Sub-10 ns CAN-FD / Hydraulic-Pressure Envelopes for Semi-Autonomous Underground Drilling", "Reuse motion-guard CanFdBusValidator + pressure-ceiling CBFs.", "MICPRO / IJCIP (USD 0)"),
        ("444", "Conveyor-Belt Friction & Thermal Fire-Risk Integrity Checks", "VM + Thermal/IR Time-Series Sim", "Early Hot-Roller Detection Resistant to Optical Blinding and Frozen-Stream Spoofing", "Combine vision-guard saturation/freeze checks + thermal ramp-rate alerts.", "IJCIP / Reliability Eng. (USD 0)"),
        ("445", "Underground Leaky-Feeder Radio Control-Frame Fuzzing", "VM + Synthetic Frames + libFuzzer", "Memory-Safe Hardening of Tunnel Communications Gateways Against Malformed Control Packets", "Clang 21 libFuzzer+ASan+UBSan + CBMC bounds verification.", "JISA / MICPRO (USD 0)"),
    ]),
    ("Domain D60: Precision Manufacturing, CNC, Additive & Semiconductor Packaging", [
        ("446", "CNC G-Code / STEP CAM-File Injection & Toolpath Safety Barriers", "VM + Synthetic G-Code + Kinematics", "Pre-Execution Semantic Bounds Checking Blocking Spindle Overspeed and Fixture-Collision G-Code", "Bounded zero-copy G-code parser + motion-guard accel/workspace CBFs.", "AEI / J. Manuf. Sys. (USD 0 Hybrid)"),
        ("447", "Industrial Laser-Cutter & Robotic-Welder Interlock Proofs", "VM + CBMC 6.6.0 + Z3 4.13.3", "Formally Verifying Door-Open, Curtain-Break, and Power-Cutoff Safety Logic in Manufacturing Cells", "Encode interlock state machines in Z3; prove laser-on + open-guard UNSAT.", "IJCIP / Formal Aspects (USD 0)"),
        ("448", "Injection-Molding Pressure, Clamp & Thermal Safety Envelopes", "VM + Process ODE Sim", "Separating Resin-Viscosity Drift From Malicious PLC Parameter Writes in Precision Molding", "Transfer prop22 wear-vs.-attack model + inline parameter bounds.", "AEI / J. Manuf. Sys. (USD 0 Hybrid)"),
        ("449", "PCB Optical-Inspection (AOI) Defect-Masking Spoof Screening", "VM + Open PCB Defect Datasets", "Detecting Adversarial Pixel Perturbations That Hide Solder/Bridge Defects on Electronics Lines", "Calibrated ONNX + vision-guard blinding/freeze checks + RAM-only processing.", "AEI / MICPRO (USD 0)"),
        ("450", "Cleanroom Particle-Counter & Differential-Pressure Replay Guards", "VM + Synthetic Cleanroom Telemetry", "Tamper-Evident Continuous Monitoring of ISO-Class Cleanroom Air-Handling Loops", "Replay-window checks + cross-zone pressure-gradient conservation invariants.", "IJCIP / JISA (USD 0)"),
    ]),
    ("Domain D61: Retail, Smart Locks, Elevators & Physical Access Control", [
        ("451", "POS / NFC Payment-Terminal Firmware Parser Hardening", "VM + Clang 21 libFuzzer + CBMC", "Zero-Allocation TLV/EMV Parsing Hardening Against Malformed Tap-to-Pay Card Payloads", "Bounded BER-TLV walker verified with CBMC --unwind + dict-guided fuzzing.", "JISA / Cybersecurity (USD 0)"),
        ("452", "Smart-Lock (BLE / Zigbee / Thread) Relay & Replay Proofs", "VM + CBMC 6.6.0 + Z3 4.13.3", "Formalizing Challenge-Response, Timeout, and Key-Rotation Rules for Residential Access Control", "Adapt ccsds-guard replay proofs + Z3 state-machine verification.", "JISA / Cybersecurity (USD 0)"),
        ("453", "Automated Parcel-Locker Access-Code Replay & DoS Guards", "VM + Synthetic Locker API Traces", "Bounding Brute-Force and Race-Condition Door-Unlock Bugs via Formal State Verification", "Z3 single-use-token invariants + rate-limiting CBFs.", "JISA / JSA (USD 0)"),
        ("454", "Self-Checkout Weight-Scale vs. Edge-Vision Consistency Checks", "VM + Open/Synthetic Retail Data", "Privacy-Preserving Zero-Disk Loss-Prevention Fusion Without Retaining Customer Video", "RAM-only frame scoring + physical weight-consistency anomaly gate.", "IJIMAI / MICPRO (USD 0)"),
        ("455", "Smart Elevator & Escalator Safety-Brake Bus Interlocks", "VM + Synthetic CAN/Modbus Elevator Sim", "Deterministic Speed, Door-Interlock, and Overload Verification for Connected Building Transport", "Reuse ics-guard + motion-guard bounds + Z3 door-open/motion-off proof.", "IJCIP / Reliability Eng. (USD 0)"),
    ]),
    ("Domain D62: Law, Courts, IP, Patents & Algorithmic Regulatory Auditing", [
        ("456", "Court-Filing PDF/A Tamper-Evident Cryptographic Vaults", "VM + OpenSSL 3.5.5 + PDF/A Samples", "Post-Quantum Signed Judicial Document Pipelines Preventing Silent Post-Filing Substitution", "Bounded PDF header checks + ML-DSA Merkle notarization timestamps.", "Digital Investigation / Gov. Info. Q. (USD 0)"),
        ("457", "Patent Prior-Art Citation Provenance & AI-Hallucination Auditing", "VM + Open Patent Text + Local SLM", "Verifying Every Generated Patent Claim and Citation Against Immutable Signed Source Indexes", "Deterministic citation-match gate + calibrated hallucination abstention.", "Scientometrics / IJIMAI (USD 0)"),
        ("458", "Legal-Clause to Smart-Contract Rule Consistency in Z3", "VM + Z3 4.13.3 + Formal Spec Templates", "Detecting Contradictions Between Natural-Language SLA Deadlines and Executable Code Policies", "Translate parameterized terms into SMT; prove deadline/penalty consistency.", "AI and Law (USD 0 Hybrid) / JISA"),
        ("459", "Algorithmic Collusion & Coordinated Pricing-Drift Auditing", "VM + Synthetic Market Time Series", "Detecting Tacit Collusion Patterns Across Automated E-Commerce Pricing Bots Without Private Data", "Cross-vendor correlation + conformal outlier screening on public price scrapes.", "IJIMAI / Financial Innovation (USD 0)"),
        ("460", "Automated GDPR DSAR & Data-Retention Deletion Verification", "VM + Z3 + Synthetic DB Schemas", "Proving Complete Data-Erasure Reachability Across Foreign-Key and Log Pipelines in SMT", "Encode retention policies + schema graphs in Z3; flag orphaned personal fields.", "Cybersecurity / Gov. Info. Q. (USD 0)"),
    ]),
    ("Domain D63: Libraries, Museums, Cultural Heritage & Archival Preservation", [
        ("461", "Museum Conservation HVAC, Humidity & UV-Exposure CBFs", "VM + Thermal/Humidity ODE Sim", "Preventing Irreversible Artwork Degradation From Spoofed Environmental-Control Commands", "Slow-drift conservation ODEs + inline write-limit barriers + signed alerts.", "IJCIP / J. Cultural Heritage (USD 0 Hybrid)"),
        ("462", "Digital-Archive Metadata Integrity & Format-Migration Audits", "VM + Open Metadata (Dublin Core/METS)", "Cryptographically Verifiable Long-Term Preservation Chains Detecting Silent Bit-Rot or Edits", "Hash-chained manifests + SLH-DSA long-horizon archive signatures.", "Digital Investigation / JISA (USD 0)"),
        ("463", "Historical-Document Scan Provenance & Anti-Forgery Screening", "VM + Open Archival Scan Datasets", "Zero-Cloud Provenance Receipts and Manipulation Checks for Digitized Manuscripts", "C2PA-style manifest signing + lightweight frequency-domain tampering detector.", "J. Cultural Heritage / IJIMAI (USD 0)"),
        ("464", "Library SIP2 / NCIP Patron-Privacy Protocol Hardening", "VM + Clang 21 libFuzzer + Synthetic", "Eliminating Patron-Record Leakage and Crash Risks in Legacy Library Self-Check Protocols", "Zero-copy bounded parser + RAM-only session scrubbing + fuzzing audit.", "JISA / Cybersecurity (USD 0)"),
        ("465", "Cultural-Heritage 3D-Scan (OBJ / PLY) Loader Sandboxing", "VM + Wasm3 + libFuzzer", "Safe Interactive Viewing of Publicly Shared Archaeological 3D Models via Wasm3 Hardening", "Track-1 Wasm3 sandbox + bounds-checked mesh parser.", "JSA / Computers & Graphics (USD 0)"),
    ]),
    ("Domain D64: Election Transparency, Civic Auditing & Public Trust", [
        ("466", "Risk-Limiting Audit (RLA) Reproducible Statistical Verifiers", "VM + Python + Synthetic Tallies", "Deterministic, Audited Software Checking Post-Election Statistical Margin Proofs", "Open reproducible Python/C++20 verifier with SHA-256 input/output receipts.", "Gov. Info. Q. / JISA (USD 0)"),
        ("467", "Open-Ballot Cryptographic Inclusion-Proof Checkers (Wasm3)", "VM + Wasm3 + OpenSSL 3.5.5", "Browser-Runnable Zero-Telemetry Verifiers Allowing Citizens to Audit Published Merkle Proofs", "Minimal Wasm3 verifier compiled from Rust/C++20; zero server state.", "Gov. Info. Q. / Cybersecurity (USD 0)"),
        ("468", "Election-Night Reporting CSV / JSON Feed Integrity Vaults", "VM + Synthetic Result Feeds", "Detecting Silent Truncation, Duplicate Precincts, or Schema Spoofing in Public Tally Feeds", "Zero-copy parser + conservation invariants (votes <= registered!) + ML-DSA logs.", "Gov. Info. Q. / JISA (USD 0)"),
        ("469", "Anonymous Whistleblower Drop-Box Zero-Metadata Proxies", "VM + eBPF LSM + RAM-Only Ring", "Hardened Volatile Submission Gateways Formally Stripping Timing, IP, and File Metadata", "Combine vision-guard zeroization + bpf LSM disk-deny rules + CBMC checks.", "Cybersecurity / JISA (USD 0)"),
        ("470", "Automated Verification of Official Public Press Releases", "VM + OpenSSL 3.5.5 + Web Proxy", "Combating Spoofed Government Statements via DNS/TLS-Bound Post-Quantum Provenance Tags", "Lightweight browser/CLI verifier checking ML-DSA/C2PA signatures on notices.", "Cybersecurity / Gov. Info. Q. (USD 0)"),
    ]),
    ("Domain D65: Oceanography, Hydrology, Polar Science & Subsea Systems", [
        ("471", "AUV / ROV Acoustic-Modem Command Replay & Bounds Guards", "VM + Synthetic Acoustic Frames", "128-Bit Anti-Replay Windows and Depth/Ballast CBFs for Civilian Oceanographic Drones", "Extend ccsds-guard + motion-guard to high-latency subsea links.", "Ocean Eng. / IJCIP (USD 0 Hybrid)"),
        ("472", "Deep-Sea Observatory Hydrophone Telemetry Anti-Spoofing", "VM + Open Ocean-Acoustic Data", "Separating Authentic Cetacean/Seismic Signals From Sensor Faults and Data Injection", "Spectral anomaly screening + conformal false-alarm capping.", "Ecological Informatics / Ocean Eng. (USD 0)"),
        ("473", "River-Gauge Flash-Flood Early-Warning Integrity Gates", "VM + Open Hydrological Series", "Protecting Downstream Communities Against Stuck or Spoofed Water-Level Telemetry", "Hydrological continuity ODE + freeze/spike checks + cross-station consensus.", "Environmental Modelling / IJCIP (USD 0)"),
        ("474", "Polar Ice-Core Drilling Thermal & Winch-Torque CBFs", "VM + Thermal/Mechanical ODE Sim", "Fail-Closed Local Safety Envelopes for Remote Arctic/Antarctic Scientific Drilling Rigs", "Offline zero-cloud ics-guard/motion-guard variant verified in CBMC/Z3.", "IJCIP / Control Eng. Practice (USD 0)"),
        ("475", "Coastal Tide-Station & Salinity Sensor Calibration-Drift Detection", "VM + Open NOAA/IOC Tide Data", "Long-Horizon Separation of Sea-Level Trend Signals From Gradual Sensor Biofouling Drift", "Transfer prop22 disentangled aging-vs.-anomaly methodology to tide stations.", "Ocean Eng. / AEI (USD 0)"),
    ]),
    ("Domain D66: Energy Markets, Grid Balancing & Renewable Controls", [
        ("476", "Solar Inverter (SunSpec / Modbus) Curtailment-Attack Gates", "VM + Synthetic SunSpec Frames", "Zero-Allocation Allowlisting Blocking Rogue Reactive-Power and Disconnect Commands", "Direct extension of ics-guard ModbusTcpValidator to SunSpec register maps.", "IJCIP / Int. J. Electr. Power (USD 0)"),
        ("477", "Wind-Turbine Pitch, Yaw & Rotor-Overspeed Safety CBFs", "VM + Open Wind SCADA (Engie/NREL)", "Preventing Overspeed and Fatigue Damage Under Spoofed Anemometer or Pitch Commands", "Extend motion-guard accel/torque CBF + real open turbine SCADA validation.", "AEI / IJCIP / Renewable Energy (USD 0)"),
        ("478", "Pumped-Hydro Spillway Scheduling & Dam-Level Invariant Proofs", "VM + Hydraulic Mass-Balance Sim", "Formally Verifying Flood-Margin and Gate-Opening Limits Against Malicious Dispatch Writes", "Z3 QF_NRA reservoir mass-balance + rate-of-change barrier proofs.", "IJCIP / Int. J. Electr. Power (USD 0)"),
        ("479", "Nuclear-Decommissioning Robot Dose-Rate & Motion Safety Gates", "VM + Kinematic + Radiation Sim", "Deterministic Motion/Exposure Barriers for Remote Civil Decommissioning Manipulators", "Reuse motion-guard Option A CBF + cumulative dose-rate barrier.", "IJCIP / Reliability Eng. (USD 0)"),
        ("480", "Wholesale Electricity Clearing-Price Manipulation Screening", "VM + Public ENTSO-E / Open Grid Data", "Conformal Outlier Detection Catching Spoofed Bid/Load Signals in Day-Ahead Markets", "Paper B v2 calibrated ONNX + cross-border physical transmission bounds.", "Int. J. Electr. Power / Financial Innov. (USD 0)"),
    ]),
    ("Domain D67: Assistive Mobility, Independent Living & Home Safety", [
        ("481", "Powered-Wheelchair Tip-Over, Stair & Speed Control Barriers", "VM + Kinematic Stability Sim", "Zero-Allocation Inline Safety Clamps Protecting Users From Spoofed Joystick/Sensor Inputs", "Apply motion-guard ISO/TS 15066 SSM stopping-distance inversion!", "Control Eng. Practice / MICPRO (USD 0)"),
        ("482", "Smart Medication-Dispenser Overdose & Schedule Interlocks", "VM + CBMC 6.6.0 + Z3 4.13.3", "Formally Verifying Minimum-Interval Lockout and Dose-Count Limits in Home Dispensers", "CBMC/Z3 cooldown & monotonic counter proofs preventing double-dispense.", "J. Biomed. Inform. / IJCIP (USD 0)"),
        ("483", "Smart-Bed Pressure-Ulcer Monitoring (Zero-Disk Privacy)", "VM + Synthetic Pressure-Matrix Maps", "Low-Power Edge Pose-Shift Reminders With Formal Volatile-Memory Zeroization", "RAM-only pressure array + CBMC zeroize post-condition + gentle alerting.", "Biomed. Signal Proc. / IJIMAI (USD 0)"),
        ("484", "Smart Kitchen Stove / Gas Shutoff Thermal-Safety Barriers", "VM + Thermal ODE Sim", "Fail-Safe Local Automatic Shutoff Resistant to Wi-Fi Dropouts and Spoofed App Commands", "Offline ics-guard-style thermal CBF with zero cloud dependency.", "IJCIP / MICPRO (USD 0)"),
        ("485", "Indoor Air-Quality (VOC / CO2 / PM2.5) Spoof-Resistant HVAC", "VM + Indoor Airflow ODE Sim", "Detecting Frozen or Tampered Air-Quality Sensors Driving Energy-Waste or Stale-Air Modes", "Mass-balance CO2 plausibility + freeze/saturation rules + conformal alerts.", "AEI / Energy & Buildings (USD 0 Hybrid)"),
    ]),
    ("Domain D68: HCI, Usable Security, Ethics & Privacy-Friendly UX", [
        ("486", "Automated Dark-Pattern & Manipulative-UI DOM Auditing", "VM + Public Web Snapshot Corpora", "Lightweight Client-Side Detection of Deceptive Consent and Subscription-Trap Patterns", "Bounded DOM feature extraction + calibrated ONNX classifier (zero telemetry).", "IJIMAI / Computers in Human Behavior (USD 0)"),
        ("487", "Cookie-Consent Banner GDPR Compliance Verification", "VM + Synthetic/Public Banner Traces", "Checking Whether 'Reject All' Actually Blocks Tracking Requests Using eBPF/Proxy Audits", "Compare stated consent state vs. actual outbound tracker connections.", "Cybersecurity / Gov. Info. Q. (USD 0)"),
        ("488", "Passwordless Recovery-Flow Formal Security & Usability Proofs", "VM + Z3 4.13.3 + Flow Models", "Eliminating Weak Backup-Code and Social-Recovery Bypasses in Consumer Passkey Apps", "Model recovery graphs in Z3; verify attacker quorum impossibility.", "JISA / Cybersecurity (USD 0)"),
        ("489", "Notification-Fatigue Conformal Throttling for Consumer Devices", "VM + Open Alert/Log Traces", "Reducing Alarm Overload via Uncertainty-Ranked Conformal Alert Batching", "Generalize prop22 FQR-control philosophy to everyday user notifications.", "IJIMAI / Empirical SE (USD 0)"),
        ("490", "Evaluating Human Trust Under Calibrated vs. Raw AI Risk Scores", "VM + Synthetic Task Scenarios", "Benchmarking Decision Accuracy When Edge Safety Systems Expose Conformal Confidence Bands", "Pair interpretable heads (prop22) + local SLM summaries in structured evals.", "IJIMAI / EAAI / AI & Society (USD 0)"),
    ]),
    ("Domain D69: Model-Based Systems Engineering (MBSE) & Digital Verification", [
        ("491", "SysML v2 Architecture-to-SMT Consistency Verification", "VM + Z3 4.13.3 + JSON/SysML Specs", "Detecting Safety-Requirement Contradictions Early by Compiling SysML v2 Blocks to SMT", "Parse component ports/constraints into Z3; verify interface type & range safety.", "JSA / AEI / Empirical SE (USD 0)"),
        ("492", "FMI / FMU Co-Simulation Wrapper Fuzzing & Bounds Hardening", "VM + Clang 21 libFuzzer + FMI Shims", "Securing Multi-Physics Engineering Co-Simulation Pipelines Against Malformed FMU Packages", "Zero-copy zip/XML/state-array bounds checks + ASan/UBSan audits.", "JSA / SoftwareX / Empirical SE (USD 0)"),
        ("493", "ROS 2 / DDS QoS & SROS2 Access-Policy SMT Proofs", "VM + Z3 4.13.3 + XML Permissions", "Proving Zero Unauthorized Topic Publish/Subscribe Paths Across Multi-Robot ROS 2 Graphs", "Translate SROS2 permission XML to Z3 reachability checks; catch wildcards.", "IJCIP / JISA / Robotics (USD 0)"),
        ("494", "Simulink / Modelica-to-C11 Codegen CBMC Equivalence Checks", "VM + OpenModelica/C11 + CBMC 6.6.0", "Verifying Absence of Overflow, NaN, and Boundary Drift Between Control Models and C11 Output", "Compile generated C11 models with -DCB_FORMAL_CBMC=1 (exact ics-guard recipe!).", "JSA / Control Eng. Practice (USD 0)"),
        ("495", "HIL-Interface Ethernet Framing Bounds & Latency Assurance", "VM + veth + libFuzzer + rdtscp", "Sub-10 ns Input/Output Sanitization Protecting Expensive Hardware-in-the-Loop Rigs", "Deploy zero-copy std::span guards between digital simulators and external rigs.", "MICPRO / JSA / IJCIP (USD 0)"),
    ]),
    ("Domain D70: Grand 500-Track Master Synthesis & 2032 Open-Assurance Ecosystem", [
        ("496", "Cross-Jurisdictional Cyber-Safety Certification Crosswalk (EU/UK/JP/AU)", "VM + Structured JSON Compliance Matrix", "Mapping One Unified CBMC/Z3/libFuzzer/ONNX Evidence Bundle Across CRA, NIS2, IEC 62443, and ISO", "Automate evidence reuse across international regulatory standards with zero bloat.", "IJCIP / Cybersecurity / Policy (USD 0)"),
        ("497", "Self-Auditing Living Research-Artifact Repositories", "VM + Python + OpenSSL 3.5.5 + TeX", "Continuous Automated Checks Ensuring Every Paper Table Matches Live JSON/CTest Ledgers Verbatim", "Generalize our own verbatim-metric audit discipline into an open-science framework.", "Empirical SE / Scientometrics / SSRN (USD 0)"),
        ("498", "Constraint-Aware PhD / M.Sc. Research-Track Recommender", "VM + Structured 500-Track JSON Graph", "Matching Student Hardware, Budget, Timeline, and Venue Constraints Across 500 Structured Tracks", "Encode hardware, solver, domain, and USD-0 venue tags into a searchable index.", "IJIMAI / Education Tech / SSRN (USD 0)"),
        ("499", "Sustainable Open-Source Security Governance & Contributor Onboarding", "VM + Documentation + CTest Kits", "Designing Reproducible Zero-Cost Onboarding Pipelines for Independent Security Maintainers", "Synthesize clean modular build/test/formal/catalog templates across 500 tracks.", "Empirical SE / JSA / SSRN (USD 0)"),
        ("500", "GRAND 500-TRACK CAPSTONE: The Verified Sovereign Ecosystem (2027-2032)", "VM + Optional Global Partner Consortia", "Five Hundred Paths to Verified, Privacy-First, Affordable Computing: A Complete 2027-2032 Blueprint Across Physical, Digital, Biological, Scientific, and Civic Society", "Grand master synthesis uniting Volumes 09 (01-100), 11 (101-150), 12 (151-200), 13 (201-250), 14 (251-300), 15 (301-400), and 16 (401-500).", "Open Monograph / Multi-Volume Book / Consortium Blueprint (USD 0)"),
    ]),
]


def main():
    lines = [
        "# Aryorithm / Blackbox Sentinel — Wave-7 Final Expansion Catalog: Science, Bio, Industry & Future Society (Tracks 401-500)",
        "",
        "**Author & Chief Architect:** Kamran Saberifard (ORCID: `0009-0002-7822-6168`, Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran — Pre-Incorporation Clean Edition, January 1, 2027)  ",
        "**Catalog Continuity:** Completes the full **`500`-track** zero-overlap roadmap spanning `09_100` (`01-100`), `11_horizon` (`101-150`), `12_frontier` (`151-200`), `13_beyond_horizon` (`201-250`), `14_sensing` (`251-300`), `15_tracks_301_to_400` (`301-400`), and this final volume (`401-500`).  ",
        "**Scope:** Proteomics/drug discovery, specialty medicine, veterinary/One-Health, fusion/cryogenics, petrochemical process safety, food processing, civil aviation/ATM, construction/bridges/dams, mining, CNC/additive manufacturing, retail/access control, law/courts/IP, cultural heritage, election transparency, oceanography/hydrology, energy markets/renewables, aging-in-place, HCI/usable security, MBSE/SysML/ROS 2, and the grand `500`-track synthesis.  ",
        "**Honest Scope Note:** Every track defines a concrete VM/simulation/open-dataset starting path (no unavailable physical labs, rigs, or chips assumed locally). All research is strictly defensive and civil-safe.  ",
        "**Anchor DOI Lineage:** CERN / Zenodo `10.5281/zenodo.23598779` | Elsevier SSRN `10.2139/ssrn.7753821` | `10.2139/ssrn.7761780` | `10.2139/ssrn.5446575`",
        "",
        "---",
        "",
    ]

    for dom_title, tracks in DOMAINS:
        lines.append("## " + dom_title)
        lines.append("")
        for tid, short_name, hw, title_t, meth, venues in tracks:
            lines.append("### Track " + tid + ": " + short_name)
            lines.append("* **Execution Environment (Honest Scope):** `" + hw + "` | **Target Zero-APC Venues:** " + venues)
            lines.append("* **Thesis / Paper Title:** *" + title_t + "*")
            lines.append("* **Ecosystem Primitives & Methodology:** " + meth)
            lines.append("")
        lines.append("---")
        lines.append("")

    out_md = AWD / "16_tracks_401_to_500_science_bio_industry_future.md"
    out_pdf = AWD / "16_tracks_401_to_500_science_bio_industry_future.pdf"
    body_md = "\n".join(lines)
    out_md.write_text(body_md, encoding="utf-8")
    print("[WROTE] " + str(out_md) + " (" + str(out_md.stat().st_size) + " bytes)")

    compile_pdf(
        stem="tracks_401_to_500_science_bio_industry",
        title="Wave-7 Catalog: Science, Bio, Industry & Future (Tracks 401-500)",
        subtitle="Completing the 500-Track Roadmap: Pharma, Fusion, Process Safety, Aviation, Bridges, Law, Heritage, Civic Trust, Oceans & MBSE",
        body_md=body_md,
        out_pdf=out_pdf,
    )


if __name__ == "__main__":
    main()