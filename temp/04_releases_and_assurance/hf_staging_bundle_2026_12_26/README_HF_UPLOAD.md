# Future Hugging Face Upload Staging Bundle (December 26, 2026)

- Author: Kamran Saberifard, Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran
- Target VM Profile: VMware, 16 vCPUs (Intel Core i9-14900K, avx2/avx_vnni), 60 GiB RAM (54 GiB avail), 42G free on /dev/sda2, no NVIDIA GPU.
- Recommended INF-03 SLM Preset: `qwen2.5-1.5b` (`OpenVINO/Qwen2.5-1.5B-Instruct-int4-ov`).
- Compact Fallback Preset: `qwen2.5-0.5b` (`OpenVINO/Qwen2.5-0.5B-Instruct-int4-ov`, ~420 MB).
- Honest Status: No INT4 SLM weight binaries (`openvino_model.xml` / `.bin`) are present locally yet; `l3_onnx_calibrated/` holds only the small calibrated L3 ONNX autoencoders copied non-destructively.
- Future Large Upload Note: Populate `copilot_slm_int4_ov/` only when authorized for a one-time download or offline transfer; verify `openvino_model.xml` and update `staging_manifest.json` before uploading.
