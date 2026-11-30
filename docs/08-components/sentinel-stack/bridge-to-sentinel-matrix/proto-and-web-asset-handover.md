# Protobuf Schemas & Web Asset Handover

In addition to compiled binaries, `sentinel-matrix` requires access to the latest Protocol Buffer specifications (`.proto`) and the embedded Single-Page Application (SPA) web assets.

---

## 1. Synchronized Asset Inventory

```mermaid
flowchart TD
    S1["Source Repository: sentinel-nexus"]
    S2["proto/sentinel_nexus.proto sentinel-matrix/shared/proto"]
    S3["static/ sentinel-matrix/shared/web"]
    S4["index.html"]
    S5["app.js"]
    S6["fleet_topology.js"]
    S1 --> S2
    S2 --> S3
    S3 --> S4
    S4 --> S5
    S5 --> S6
```

---

## 2. Synchronization Script (`scripts/sync_assets.sh`)

```bash
#!/usr/bin/env bash
set -euo pipefail

SRC_NEXUS="/opt/sentinel-stack/src/nexus"
MATRIX_SHARED="/opt/sentinel-matrix/shared"

if [ -d "${SRC_NEXUS}" ] && [ -d "${MATRIX_SHARED}" ]; then
    echo "[*] Synchronizing Protocol Buffers and Web assets to matrix..."
    
    mkdir -p "${MATRIX_SHARED}/proto" "${MATRIX_SHARED}/web"

    # Copy protobuf definitions
    cp -u "${SRC_NEXUS}/proto/sentinel_nexus.proto" "${MATRIX_SHARED}/proto/"

    # Copy minified Web SPA assets
    cp -ru "${SRC_NEXUS}/static/"* "${MATRIX_SHARED}/web/"

    echo "[+] Web and protobuf assets synchronized successfully."
fi
```

