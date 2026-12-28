# Paper C Expanded v2 Master Summary - 134.60M Sanitized libFuzzer & 10K -O3 Dissectors

**Author:** Kamran Saberifard, Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran  
**Updated:** December 27, 2026  
**Toolchain:** Ubuntu Clang 21.1.8 (`-std=c++20 -O1 -g -fsanitize=fuzzer,address,undefined`), GNU 15.2.0 (`-O3`), TShark 4.6.4, Zeek 9.0.2 (Docker), Suricata 8.0.3 RELEASE

## Combined Sanitized Fuzzing Totals (Stage 1 + Stage 6 Verbatim)
* **Stage 1 Undirected Runs (12s/guard):** `50,702,246`
* **Stage 6 Dictionary-Guided Runs (20s/guard):** `83,897,097`
* **Grand Total Live Sanitized Runs:** **`134,599,343`** (`0` crashes / UB / hangs; dynamic `L2/L3` assurance, distinct from `L4` formal proof)
* **CTest Regression:** `5/5` ASan/UBSan golden replay targets (`0.10 s`) + `TestProdSo10kSmoke` (`0.01 s`, `RTLD_NODELETE`).

## Stage 2: Golden Corpus Replay (62 Seeds, ASan+UBSan)

| Guard | Total | Pass | Drop | p50 (ns) | p99 (ns) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| `ics-guard` | 20 | 9 | 11 | 257 | 1501 |
| `ccsds-guard` | 10 | 4 | 6 | 279 | 2440 |
| `net-guard` | 13 | 2 | 11 | 242 | 1575 |
| `motion-guard` | 9 | 4 | 5 | 225 | 1104 |
| `vision-guard` | 10 | 4 | 6 | 296 | 1726 |

## Stage 3-4: 33-Packet Differential Suite
* **Naive unguarded cast baseline:** `8 / 33` OOB or declared-length-lie triggers vs. `0` Sentinel crashes.
* **TShark 4.6.4 (`-r -` via stdin under AppArmor):** `rc=0`, `99.9 ms`, `33` pkts, `8` malformed, `13` expert error/warning frames.
* **Suricata 8.0.3:** `rc=0`, `12095.92 ms`, `72` EVE events, `50` alerts, `0` protocol anomalies.

## Stage 5: 10,000-Packet Head-to-Head (Production `-O3` `.so` via `RTLD_NODELETE` vs. World Analyzers)

| Guard (100 x 10K = 1M calls) | Wall (ms) | Mean (ns) | p50/p95/p99 (ns) | Mpps | Peak RSS (KB) | Drops |
| :--- | ---: | ---: | :---: | ---: | ---: | ---: |
| `ics-guard` | 4.84 | 4.8 | 20/23/29 | 206.74 | 13,168 | 242,500 |
| `ccsds-guard` | 5.93 | 5.9 | 19/28/34 | 168.56 | 13,296 | 333,300 |
| `net-guard` | 6.13 | 6.1 | 20/24/34 | 163.01 | 13,296 | 272,700 |
| `motion-guard` | 3.29 | 3.3 | 18/21/28 | 303.73 | 13,296 | 60,600 |
| `vision-guard` | 5.23 | 5.2 | 20/23/32 | 191.16 | 13,296 | 181,800 |
| **5-Guard Chained Total** | **25.43** | **25.4** | **--** | **39.33** | **13,296** | **1,090,900** |

* **TShark 4.6.4 (10K stdin):** `137.28 ms` (`13.73 us/pkt`, `72843.8 pkt/s`), `186,328 KB` RSS, `1820` malformed.
* **Zeek 9.0.2 (Docker 10K):** `487.97 ms` (`48.8 us/pkt`, `20493.1 pkt/s`), logs: `analyzer.log, conn.log, modbus.log, packet_filter.log, weird.log`.
* **Suricata 8.0.3 (10K):** `12000.99 ms` (`1200.1 us/pkt`, `833.3 pkt/s`), `642,380 KB` RSS, `15174` EVE events, `15152` alerts.
* *Methodology note:* External tools report cold batch CLI startup plus full stateful L7 parsing; Sentinel timings measure in-memory plugin compute (p50/p95/p99 include `steady_clock::now()` vDSO overhead).

## Stage 6: Protocol-Dictionary-Guided vs. Undirected libFuzzer Ablation

| Guard | NoDict Cov | Dict Cov | Delta Cov | NoDict FT | Dict FT | Delta FT | Dict Runs | Exec/s | Finding |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | :---: |
| `ics-guard` | 189 | 361 | +172 | 195 | 379 | +184 | 17,380,339 | 827,635.2 | 0 |
| `ccsds-guard` | 442 | 442 | +0 | 481 | 482 | +1 | 15,414,244 | 734,011.6 | 0 |
| `net-guard` | 381 | 400 | +19 | 441 | 460 | +19 | 16,257,528 | 774,168.0 | 0 |
| `motion-guard` | 246 | 246 | +0 | 263 | 263 | +0 | 19,184,998 | 913,571.3 | 0 |
| `vision-guard` | 333 | 338 | +5 | 379 | 384 | +5 | 15,659,988 | 745,713.7 | 0 |

## Sealed 7-Venue Publication Manifest

| Venue | Exit | Bib | Pages | Size (KB) | Overfull >10pt (max) |
| :--- | :---: | :---: | ---: | ---: | :---: |
| `elsevier/` | 0 | 0 | 11 | 226.1 | 0 (0.0pt) |
| `ieee/` | 0 | 0 | 9 | 255.4 | 0 (0.0pt) |
| `acm/` | 0 | 0 | 9 | 490.5 | 0 (0.0pt) |
| `usenix/` | 0 | 0 | 11 | 199.5 | 0 (0.0pt) |
| `mdpi/` | 0 | 0 | 13 | 233.0 | 0 (0.0pt) |
| `springer/` | 0 | 0 | 16 | 399.0 | 0 (0.0pt) |
| `industrial_dossier/` | 0 | 0 | 10 | 298.9 | 0 (0.0pt) |

## Included Stage JSON Ledgers
1. `stage0_target_and_corpus_ledger.json`
2. `stage1_libfuzzer_campaigns.json`
3. `stage2_adversarial_corpus_verdicts.json`
4. `stage3_without_vs_with_hardening_ablation.json`
5. `stage4_external_parser_differential.json`
6. `stage5_10k_world_app_head_to_head.json`
7. `stage6_dict_vs_nodict_ablation.json`
