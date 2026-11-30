# Architecture at a Glance

The diagram below maps the interaction between edge defense appliances (`blackbox-sentinel`), the central command hub (`sentinel-nexus`), continual AI retraining (`xinfer-forge`), and cloud visibility (`app.aryorithm.com`).

---

```mermaid
flowchart TD
    S1["CLOUD SAAS PORTAL: app.aryorithm.com (Optional Multi-Tenant Executive Dashboard) • Outbound HTTPS Sync (POST /api/v1/fleet/sync) • Decoup..."]
    S2["Appliance 1 / Appliance 2 / Appliance N • (Substation) / (Water Plant) / (Hospital)"]
    S1 --> S2
```

