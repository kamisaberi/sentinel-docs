---
license: cc-by-4.0
task_categories:
- time-series-forecasting
- tabular-classification
tags:
- cyber-physical-systems
- industrial-control-systems
- scada
- eBPF
- control-barrier-functions
- out-of-distribution
- explainable-ai
- survival-analysis
pretty_name: Sentinel-50-CPS
size_categories:
- 10M<n<100M
---

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24987223.svg)](https://doi.org/10.5281/zenodo.24987223)

# Sentinel-50-CPS: Multi-Domain Cyber-Physical Security & Safety Benchmark Suite

**Maintained by:** [Aryorithm Technologies B.V.](https://aryorithm.com) (Science Park 402, Amsterdam, The Netherlands)  
**Parent Research Preprint:** CERN / Zenodo DOI `10.5281/zenodo.23598779` | **14-D Sentinel Paper (SSRN):** https://dx.doi.org/10.2139/ssrn.7753821  
**License:** `CC-BY-4.0`

## Overview
`Sentinel-50-CPS` provides reproducible telemetry tables (`.csv`), link-layer industrial packet captures (`.pcap` / `.pcapng`), and binary `.slab` (`0x534C4142`) tensor vaults harvested across **13 live Docker digital twins (`Scenarios 51–63`)** and authentic external ICS/robotics/battery benchmarks (`TRITON`, `DNP3`, `IEC 104`, `Modbus`, `EtherCAT`, `SKAB`, `NASA 18650`).

## Quickstart Loader
```bash
python3 load_sentinel_50_cps.py --self-test