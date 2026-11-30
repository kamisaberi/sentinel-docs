# Mel-Spectrogram FFT Plugin (`libxinfer_plugin_melspec.so`)

The Mel-Spectrogram FFT plugin converts continuous 1D acoustic sensor signals (microphone arrays, piezoelectric vibration sensors) into 2D time-frequency spectrogram tensors for industrial predictive maintenance and acoustic anomaly detection.

---

## 1. Feature Extraction Pipeline

```mermaid
flowchart TD
    S1["[ Raw Audio Waveform (e.g. 16 kHz PCM) ]"]
    S2["Pre-Emphasis Filter: y[t] = x[t] - α x[t-1]"]
    S3["[ High-Frequency Boosted Signal ]"]
    S4["Windowing: Periodic Hann Window w[n] = 0.5 - 0.5*cos(2πn/N)"]
    S5["[ STFT Frame Segments ]"]
    S6["Real-to-Complex FFT (Cooley-Tukey / KissFFT)"]
    S7["[ Linear Power Spectrum (•X(f)•²) ]"]
    S8["Triangular Mel Filterbank Dot-Product (e.g. 64 Mel Bins)"]
    S9["[ 2D Mel-Spectrogram Tensor [1, 1, 64, T] ]"]
    S1 --> S2
    S2 --> S3
    S3 --> S4
    S4 --> S5
    S5 --> S6
    S6 --> S7
    S7 --> S8
    S8 --> S9
```

---

## 2. Configuration & Interface

```cpp
#pragma once

#include <vector>
#include <span>
#include <cmath>

namespace xinfer::plugins {

struct MelConfig {
    int32_t sample_rate{16000};
    int32_t n_fft{512};
    int32_t hop_length{160};     // 10ms hop
    int32_t win_length{400};     // 25ms window
    int32_t n_mels{64};
    float f_min{50.0f};
    float f_max{8000.0f};
};

class MelSpectrogramExtractor {
public:
    explicit MelSpectrogramExtractor(const MelConfig& config);
    ~MelSpectrogramExtractor() = default;

    // Ingests raw audio samples, outputs [1, 1, n_mels, time_steps] tensor
    void transform(
        std::span<const float> audio_samples, 
        std::vector<float>& out_spectrogram,
        size_t& out_time_steps
    );

private:
    MelConfig config_;
    std::vector<float> window_;
    std::vector<std::vector<float>> mel_filters_;
};

} // namespace xinfer::plugins
```

---

## 3. Fast Invariants

* **Pre-Computed Filterbanks:** Triangular Mel-filter matrices are calculated during plugin construction.
* **Heap Stability:** Audio frame buffers reuse pre-allocated FFT arrays.
* **Latency Profile:** $< 380\,\mu\text{s}$ for a 1-second continuous audio segment (16,000 samples).

