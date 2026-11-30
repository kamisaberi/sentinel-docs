# Central Fleet Command Plane & Collective Defense Architecture

Managing cybersecurity across distributed critical infrastructure—such as dozens of regional water treatment plants, hundreds of electrical substations, or thousands of maritime vessels—presents operational challenges:

* **Siloed Defenses:** When an edge appliance encounters an unknown zero-day exploit, other regional nodes remain vulnerable until centralized security teams release signatures days or weeks later.
* **Model Management Friction:** Deploying machine learning updates to thousands of edge appliances requires manual staging and risks deploying models that breach sub-microsecond line-rate SLAs.
* **Asset Fragmentation:** Industrial sites feature diverse sensors (Modbus PLCs, Siemens controllers, DICOM scanners, IP cameras) lacking unified hierarchical visibility.

`sentinel-nexus` is the **central nervous system** that unifies edge defense appliances into an autonomous collective defense grid.

---

## 1. The "Attacked Once, Immune Everywhere" Paradigm

```mermaid
flowchart TD
    S1["1. ADVERSARY LAUNCHES ZERO-DAY ATTACK:"]
    S2["Target: Electrical Substation Alpha (Munich East)"]
    S3["Mitigation: In-kernel eBPF drop executed in 0.82 µs."]
    S4["Emits Threat IoC to Nexus Hub via gRPC Port 50051 (Transit: ~14 ms)"]
    S5["2. NEXUS COLLECTIVE DEFENSE BUS:"]
    S6["Evaluates severity, checks originator loop suppression, and fans out rule."]
    S7["Parallel Fanout over Streaming gRPC Channels (Transit: ~18 ms)"]
    S8["3. FLEET-WIDE IMMUNITY ENFORCED:"]
    S9["Target: 4,999 Remaining Substations across Europe"]
    S10["Reaction: KernelDropInjector writes IP to blocked_ip_map in driver space."]
    S11["TOTAL FLEET SYNCHRONIZATION TIME: 32 ms (＜ 50 ms SLA Bound)"]
    S1 --> S2
    S2 --> S3
    S3 --> S4
    S4 --> S5
    S5 --> S6
    S6 --> S7
    S7 --> S8
    S8 --> S9
    S9 --> S10
    S10 --> S11
```

---

## 2. Core Pillars of `sentinel-nexus`

* **Collective Defense Engine:** Distributes threat signatures across the fleet in $< 50\,\text{ms}$, stopping automated worm propagation and coordinated botnet sweeps.
* **Dataset Curator for Active Learning:** Filters ambiguous flow records ($0.40 \le f(x) \le 0.60$) and packages them into training batches for `xinfer-forge`.
* **Canary OTA Staging & RollbackGuard:** Manages staged rollouts (`Shadow Mode` $\to$ `5% Canary` $\to$ `Fleet-Wide`), monitoring edge latency and executing emergency rollbacks if performance degrades.
* **Air-Gapped Web Command Center:** Serves an administrative dashboard on port **9443** (HTML5 Canvas radial topology, MITRE ATT&CK matrix) with a real-time Server-Sent Events (SSE) telemetry stream on port **9444**.

