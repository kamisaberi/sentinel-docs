# Bare-Metal Benchmark Testbed Specifications

To ensure scientific validity under peer-review standards, all comparative benchmarks documented in this section were conducted on an isolated bare-metal testbed adhering to standardized hardware and network topologies.

---

## 1. Testbed Hardware Specifications

```mermaid
flowchart TD
    S1["WORKSTATION & SUT (System Under Test) • • Motherboard : ASUS Pro WS W680-ACE IPMI (PCIe Gen 5) • • CPU : Intel Core i9-14900K (24 Cores, ..."]
    S2["TRAFFIC GENERATOR HARNESS (MoonGen / TRex Blaster) • • NIC : Intel 82599ES 10GbE Dual-Port SFP • • Injection : Wire-speed raw AF_PACKET S..."]
    S1 --> S2
```

---

## 2. Experimental Controls

* **CPU Core Shielding:** Core 2 and Core 3 were completely isolated from the Linux OS task scheduler via `isolcpus=2,3 nohz_full=2,3 rcu_nocbs=2,3`.
* **Dynamic Frequency Pinning:** Intel SpeedStep and Turbo Boost were locked to a constant frequency using `cpupower frequency-set -g performance`.
* **Dataset Standardization:** All systems evaluated the identical 50,000-flow slice of the Canadian Institute for Cybersecurity **CIC-IDS-2017 PortScan dataset**.

