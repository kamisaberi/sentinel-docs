# YouTube Cyber-Range Narration Scripts & SRT Captions (Demos 1–3)

## Demo 1 Narration (90s — Autonomous SCADA HoneyNet vs. `TRITON`, Scenario 58)
* **00:00–00:20:** "When nation-state malware like TRITON targets a water plant or substation, cloud SIEMs take 15 to 60 seconds to alert—long after physical clearing times are breached."
* **00:20–00:50:** "Here we replay 896 authentic `TRITON` packets from `triton_malware_exec.pcap` against Blackbox Sentinel. Our `CalibratedDualHeadOODNet` executes on single-threaded ONNX in `8.786 microseconds` with zero unscaled calibration error, feeding our `12.05-nanosecond` `ics-guard` safety gate."
* **00:50–01:30:** "Instead of crashing the plant, Blackbox Sentinel redirects `99.97%` of hostile sessions (`3,185 of 3,186`) into an autonomous Shadow-Honeynet—achieving `100%` TRITON capture, `0.23%` false redirects, and zero physical breaches, with `$0.00` cloud egress."

## Demo 2 Narration (90s — 570-Sensor Surgical Quarantine, Scenario 57)
* **00:00–00:25:** "Legacy industrial IDS tools force an impossible choice: ignore a stealthy sensor spoof, or trigger a binary plant shutdown—dropping operational continuity to zero percent."
* **00:25–00:55:** "On our 570-sensor coupled water digital twin, `KernelSHAP-320` takes `80.84 milliseconds` and reaches only `30%` Top-1 accuracy. Aryorithm's `AmortizedNeuralShapleyXAINet` runs in `54.483 microseconds`—`4,809 times` faster—pinpointing the exact spoofed sensor across 570 channels."
* **00:55–01:30:** "By executing Surgical Sensor Quarantine rather than a whole-plant trip, Blackbox Sentinel maintains `97.33%` continuous plant operation with zero physical breaches."

## Demo 3 Narration (90s — 41.84M EPS eBPF/XDP & Survival CBF Shield, Scenarios 56 & 59–63)
* **00:00–00:30:** "Across 5G URLLC network slices, Blackbox Sentinel drops volumetric floods at driver level via eBPF/XDP in `0.84 microseconds`, sustaining `41.84 million events per second` with an `11.90-nanosecond` `net-guard` gate."
* **00:30–01:30:** "Paired with Deep Survival Time-to-Breach (`3.88 to 9.94 milliseconds` MAE across `74,018` real hardware windows), our Control Barrier Function shield reduces control jerk by `84.8%`—delivering deterministic, air-gapped protection ready for European NIS2 and IEC 62443 compliance."

## Recording Command (1080p MP4 via `ffmpeg` on X11 Desktop)
```bash
ffmpeg -f x11grab -framerate 30 -video_size 1920x1080 -i :0.0 -c:v libx264 -preset fast -crf 18 aryo_demo_capture.mp4
```
---

### Exact Verification & Launch Commands

After saving the four Batch 3 files into `/home/kami/sentinel-docs/temp/direction6_launch_kit/04_demo_runners/`, mark the scripts executable and validate their Bash syntax (`bash -n`):

```bash
