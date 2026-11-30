# Subsystem 10: Bot & Automated Abuse Defense (`10_bad`)

`10_bad` detects automated scrapers, credential-stuffing bots, and DDoS flooding scripts by analyzing the **kinematic curves** of client interactions and the statistical periodicity of incoming HTTP requests.

---

## 1. Kinematic Curve Analysis

Human interactions (mouse movements, touch swipes) exhibit continuous acceleration, deceleration, and natural jitter governed by physical biomechanics. Bots generate linear vectors, programmatic Bezier curves, or instantaneous point jumps:

```mermaid
flowchart TD
    S1["HUMAN MOUSE VELOCITY PROFILE:"]
    S2["Velocity"]
    S3["Time"]
    S4["AUTOMATED BOT MOVEMENT PROFILE:"]
    S5["Velocity"]
    S6["Time"]
    S7["\ (Continuous acceleration/deceleration curves) • .---' `--. • (Instantaneous acceleration; static intervals)"]
    S1 --> S2
    S2 --> S3
    S3 --> S4
    S4 --> S5
    S5 --> S6
    S6 --> S7
```

---

## 2. Request Periodicity FFT

`10_bad` computes a Fast Fourier Transform (FFT) over the inter-arrival times of incoming requests per IP. Automated loops display sharp spectral peaks at fixed intervals (e.g., exactly every $100\,\text{ms}$), triggering automated mitigation.

