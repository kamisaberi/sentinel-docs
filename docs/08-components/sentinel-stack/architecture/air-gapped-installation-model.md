# Air-Gapped Installation & Offline Source Pre-Seeding

In classified defense installations and air-gapped industrial facilities, the target server has zero internet access to GitHub repositories or public Ubuntu package mirrors.

`sentinel-stack` supports an **Air-Gapped Pre-Seeded Deployment Mode**.

---

## 1. Offline Pre-Seeding Workflow

```mermaid
flowchart TD
    S1["[ INTERNET-CONNECTED STAGING MACHINE ]"]
    S2["1. Clones all 6 repositories with submodules:"]
    S3["git clone --recurse-submodules https://github.com/kamisaberi/＜ repo＞"]
    S4["2. Downloads offline APT package cache (.deb bundle)"]
    S5["3. Pre-downloads Python binary wheels for /opt/sentinel-stack/venv"]
    S6["4. Archives into single portable bundle: sentinel-stack-airgapped.tar.gz"]
    S7["Transferred via Secure Physical Media (USB / Data Diode)"]
    S8["[ AIR-GAPPED ON-PREMISES TARGET SERVER ]"]
    S9["1. Decompresses archive to /opt/sentinel-stack"]
    S10["2. Executes: sudo ./install.sh --offline"]
    S1 --> S2
    S2 --> S3
    S3 --> S4
    S4 --> S5
    S5 --> S6
    S6 --> S7
    S7 --> S8
    S8 --> S9
    S9 --> S10
```

---

## 2. The `--offline` Installer Mode

When executed with `--offline`:
* **Phase 1 (Dependencies):** Bypasses `apt-get update` and installs packages directly from a local `.deb` archive directory (`/opt/sentinel-stack/debs/*.deb`) using `dpkg -i`.
* **Phase 2 (Repositories):** Bypasses `git clone` and copies pre-seeded source trees directly from `/opt/sentinel-stack/src/` via `rsync`.
* **Phase 4 (Python Venv):** Installs PyTorch and ONNX wheels using pip's `--no-index --find-links=/opt/sentinel-stack/wheels/` flags.

