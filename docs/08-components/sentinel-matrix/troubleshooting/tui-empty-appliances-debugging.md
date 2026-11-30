# Troubleshooting Empty TUI Appliance Lists

When launching `make tui`, the dashboard may initialize properly but display **`Connected Appliances: 0`** despite containers running in `docker ps`.

---

## 1. Diagnosis Sequence

```mermaid
flowchart TD
    S1["TUI Displays: 'Connected Appliances: 0'"]
    S2["Check 1: Is sentinel-nexus healthy on port 50051?"]
    S3["nc -zv 10.240.0.10 50051"]
    S4["Check 2: Are edge nodes connecting to Nexus?"]
    S5["docker logs sentinel-node-01"]
    S6["Check 3: Is sentinel-monitor polling port 9444?"]
    S7["curl -N http://10.240.0.10:9444/stream"]
    S8["SUCCESS • NO ERRORS"]
    S1 --> S2
    S2 --> S3
    S3 --> S4
    S4 --> S5
    S5 --> S6
    S6 --> S7
    S7 --> S8
```

---

## 2. Verifying Edge Appliance Environment Variables

Ensure that `sentinel-node-01` through `node-03` are configured with the static IP of `sentinel-nexus`:

```bash
docker exec -it sentinel-node-01 env | grep NEXUS_HOST
# Expected Output: NEXUS_HOST=10.240.0.10
```

If `NEXUS_HOST` is set to `localhost` or `127.0.0.1`, the containerized node attempts to connect to itself rather than the Nexus hub. Update `docker-compose.yml` to set:

```yaml
environment:
  - NEXUS_HOST=10.240.0.10
  - NEXUS_PORT=50051
```

