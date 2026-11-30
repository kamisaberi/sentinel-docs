# The Zero-CDN Invariant: Absolute Network Isolation

Commercial enterprise security web dashboards frequently rely on Content Delivery Networks (CDNs) to fetch frontend dependencies: Google Fonts, Bootstrap CSS, FontAwesome icons, or Cloudflare-hosted React/Vue runtimes.

In air-gapped industrial, healthcare, and defense networks, external requests cause loading timeouts, broken user interfaces, and severe regulatory violations. `blackbox-sentinel` enforces an **absolute Zero-CDN Guarantee**.

---

## 1. Zero External Asset Dependencies

```mermaid
flowchart TD
    S1["CONVENTIONAL WEB CONSOLE (Vulnerable to Outages & Data Leakage):"]
    S2["Browser"]
    S3["fonts.googleapis.com"]
    S4["cdn.jsdelivr.net"]
    S5["Result: 30-Second Browser Timeout, Broken CSS, Script Execution Errors"]
    S6["BLACKBOX-SENTINEL EMBEDDED CONSOLE (100% Air-Gapped Compliant):"]
    S7["sentinel:8443"]
    S8["[ Serves Self-Contained In-Memory Asset Bundle ]"]
    S9["Embedded Pure CSS (Custom Obsidian/Cyan Theme)"]
    S10["Embedded Vanilla JavaScript (No External Frameworks)"]
    S11["Inline SVG Vector Icons & HTML5 Canvas Rendering"]
    S12["ZERO External Network Calls ($0.00 Egress)"]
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
    S11 --> S12
```

---

## 2. In-Memory Asset Compilation (`EmbeddedWebAssets.hpp`)

Static HTML, CSS, JavaScript, and SVG assets are minified, compressed with gzip, and converted into binary C++ byte arrays during compilation using a custom CMake tool (`bin2c`):

```cpp
#pragma once

#include <cstdint>
#include <span>

namespace sentinel::web {

// Statically compiled in-memory compressed assets
extern const uint8_t INDEX_HTML_GZ[];
extern const size_t INDEX_HTML_GZ_LEN;

extern const uint8_t APP_JS_GZ[];
extern const size_t APP_JS_GZ_LEN;

class AssetManager {
public:
    static std::span<const uint8_t> get_asset(std::string_view path, std::string_view& out_mime_type) noexcept {
        if (path == "/" || path == "/index.html") {
            out_mime_type = "text/html; charset=utf-8";
            return {INDEX_HTML_GZ, INDEX_HTML_GZ_LEN};
        }
        if (path == "/app.js") {
            out_mime_type = "application/javascript; charset=utf-8";
            return {APP_JS_GZ, APP_JS_GZ_LEN};
        }
        out_mime_type = "text/plain";
        return {};
    }
};

} // namespace sentinel::web
```

---

## 3. Auditing the Zero-CDN Guarantee

Verify that the web interface makes zero outbound requests by inspecting browser network calls with `curl`:

```bash
# Verify headers and payload
curl -k -I https://localhost:8443/
```

Check the response body to confirm all fonts, stylesheets, and scripts are served with internal relative paths (`href="/style.css"`, `src="/app.js"`), with zero external `http://` or `https://` references.

