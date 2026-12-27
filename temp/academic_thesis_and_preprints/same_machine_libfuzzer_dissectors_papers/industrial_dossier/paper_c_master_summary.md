# Paper C Master Summary — 50.70M Sanitized `libFuzzer` + Differential PCAP Study

**Author:** Kamran Saberifard, Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran  
**Date:** December 27, 2026  
**Toolchain:** Ubuntu Clang 21.1.8 (`-std=c++20 -O1 -g -fsanitize=fuzzer,address,undefined`), TShark 4.6.4, Suricata 8.0.3 RELEASE

## Sealed Headline Metrics (`stage0..stage4` Verbatim)
* **CTest ASan/UBSan Golden Replay:** `5 / 5` PASS in `0.10 s` (`62` structured seeds, `p50 = 225–296 ns`, `p99 = 1,104–2,440 ns`)
* **Live Sanitized `libFuzzer` Runs:** **`50,702,246` total**, **`0` crashes**, **`0` UB**, **`0` hangs**
  * `ics-guard`: `13,230,701` runs (`1,017,746.2 exec/s`), `cov 164 -> 189`, `ft 195`, `496 MB RSS`
  * `ccsds-guard`: `7,730,270` runs (`594,636.2 exec/s`), `cov 129 -> 442` (`3.43x`), `ft 481`, `521 MB RSS`
  * `net-guard`: `9,036,807` runs (`695,139.0 exec/s`), `cov 160 -> 381` (`2.38x`), `ft 441`, `500 MB RSS`
  * `motion-guard`: `11,461,700` runs (`881,669.2 exec/s`), `cov 83 -> 246` (`2.96x`), `ft 263`, `526 MB RSS`
  * `vision-guard`: `9,242,768` runs (`710,982.2 exec/s`), `cov 128 -> 333` (`2.60x`), `ft 379`, `538 MB RSS`
* **Ablation & World Parsers (`differential_suite.pcap`, 33 pkts, `2,676 B`):**
  * Naive unguarded cast baseline: **`8 / 33`** OOB/declared-length-lie triggers
  * Sentinel 5 guards: **`0`** ASan/UBSan crashes (`33 / 33` safe)
  * `TShark 4.6.4` (`-r -` via stdin to satisfy AppArmor dotfile policy): `rc=0`, **`99.9 ms`**, `33/33` packets, **`8`** `[Malformed Packet]`, **`13`** expert error/warning frames
  * `Suricata 8.0.3 RELEASE`: `rc=0`, **`12,095.92 ms`**, `72` EVE events, `50` alerts, `0` protocol anomalies

## Included Stage JSON Ledgers
1. `stage0_target_and_corpus_ledger.json`
2. `stage1_libfuzzer_campaigns.json`
3. `stage2_adversarial_corpus_verdicts.json`
4. `stage3_without_vs_with_hardening_ablation.json`
5. `stage4_external_parser_differential.json`
