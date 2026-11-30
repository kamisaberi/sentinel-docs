// ==============================================================================
// ARYORITHM SOVEREIGN MERMAID ENGINE:
// 1. Intercepts closed Shadow DOMs ({ mode: 'closed' } -> { mode: 'open' })
// 2. Injects SVG Linear Gradients, Neon Glow Filters & Semantic Node Coloring
//    (Crimson #FF3366 for Threats, Emerald #00FFA3 for Verified/Kernel, Cyan #00E5FF)
// 3. Animates flowing telemetry pulses along edge arrows
// 4. Adds an Interactive HUD Toolbar (Zoom In / Zoom Out / Reset / Fullscreen)
// ==============================================================================
(function () {
  // 0. Force all Shadow DOMs (specifically Material's closed Mermaid shadow roots) to be open
  const origAttachShadow = Element.prototype.attachShadow;
  if (origAttachShadow && !Element.prototype.__aryoShadowPatched) {
    Element.prototype.attachShadow = function (init) {
      const openInit = Object.assign({}, init, { mode: "open" });
      const shadow = origAttachShadow.call(this, openInit);
      this.__aryoShadowRoot = shadow;
      return shadow;
    };
    Element.prototype.__aryoShadowPatched = true;
  }

  // 1. Single-open sidebar accordion behavior
  document.addEventListener("change", (event) => {
    const target = event.target;
    if (!target || !target.classList || !target.classList.contains("md-nav__toggle") || !target.checked) {
      return;
    }
    const sidebar = target.closest(".md-sidebar--primary");
    if (!sidebar) return;

    const currentItem = target.closest(".md-nav__item");
    const parentList = currentItem ? currentItem.parentElement : null;
    if (!parentList) return;

    Array.from(parentList.children).forEach((sibling) => {
      if (sibling !== currentItem) {
        const siblingToggle = sibling.querySelector(":scope > input.md-nav__toggle");
        if (siblingToggle && siblingToggle.checked) {
          siblingToggle.checked = false;
        }
      }
    });
  });

  // 2. SVG CSS for Dark & Light Modes inside the open Shadow DOM
  const SHADOW_CSS_DARK = `
    @keyframes aryoPulseFlow {
      to { stroke-dashoffset: -28; }
    }
    svg {
      font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif !important;
      display: block !important;
      margin: 0 auto !important;
      width: auto !important;
      max-width: 100% !important;
      height: auto !important;
      padding: 6px !important;
    }
    /* Subgraph / Cluster Boxes */
    .cluster rect {
      fill: rgba(13, 17, 26, 0.78) !important;
      stroke: rgba(0, 229, 255, 0.45) !important;
      stroke-width: 1.5px !important;
      stroke-dasharray: 7 4 !important;
      rx: 12px !important;
      ry: 12px !important;
      filter: drop-shadow(0 8px 20px rgba(0, 0, 0, 0.55));
    }
    .cluster-label .nodeLabel, .cluster text, .cluster span {
      color: #00E5FF !important;
      fill: #00E5FF !important;
      font-weight: 700 !important;
      font-size: 13px !important;
      letter-spacing: 0.04em !important;
      text-transform: uppercase !important;
    }
    /* Default Node Boxes (Cyan Cyber-Defense) */
    .node rect, .node polygon, .node circle, .node path, .basic.label-container {
      fill: url(#aryoGradCyan) !important;
      stroke: #00E5FF !important;
      stroke-width: 1.75px !important;
      rx: 10px !important;
      ry: 10px !important;
      filter: drop-shadow(0 4px 14px rgba(0, 229, 255, 0.18));
      transition: all 0.2s ease !important;
    }
    /* Semantic Threat Nodes (Crimson #FF3366) */
    .node.aryo-node-threat rect, .node.aryo-node-threat polygon, .node.aryo-node-threat path {
      fill: url(#aryoGradThreat) !important;
      stroke: #FF3366 !important;
      stroke-width: 2px !important;
      filter: drop-shadow(0 4px 16px rgba(255, 51, 102, 0.28)) !important;
    }
    /* Semantic Kernel / Verified / Safety Nodes (Emerald #00FFA3) */
    .node.aryo-node-kernel rect, .node.aryo-node-kernel polygon, .node.aryo-node-kernel path {
      fill: url(#aryoGradKernel) !important;
      stroke: #00FFA3 !important;
      stroke-width: 1.85px !important;
      filter: drop-shadow(0 4px 16px rgba(0, 255, 163, 0.22)) !important;
    }
    /* Semantic Telemetry / AI / Hardware Nodes (Amber #FFB800) */
    .node.aryo-node-amber rect, .node.aryo-node-amber polygon, .node.aryo-node-amber path {
      fill: url(#aryoGradAmber) !important;
      stroke: #FFB800 !important;
      stroke-width: 1.75px !important;
      filter: drop-shadow(0 4px 14px rgba(255, 184, 0, 0.20)) !important;
    }
    /* Node Typography */
    .node .label, .nodeLabel, .node text, span.nodeLabel, foreignObject div {
      color: #F0F4F8 !important;
      fill: #F0F4F8 !important;
      font-weight: 600 !important;
      font-size: 13.5px !important;
      line-height: 1.4 !important;
    }
    /* Animated Telemetry Flow Edges */
    .edgePath .path, .flowchart-link {
      stroke: #00E5FF !important;
      stroke-width: 2px !important;
      stroke-dasharray: 8 6 !important;
      animation: aryoPulseFlow 1.35s linear infinite !important;
      filter: drop-shadow(0 0 6px rgba(0, 229, 255, 0.35));
    }
    .marker, marker path {
      fill: #00FFA3 !important;
      stroke: #00FFA3 !important;
    }
    /* Pill-Shaped Edge Labels */
    .edgeLabel, .edgeLabel rect, .labelBkg {
      background-color: #07090E !important;
      fill: #07090E !important;
      stroke: #1A2232 !important;
      border: 1px solid rgba(0, 255, 163, 0.40) !important;
      border-radius: 999px !important;
      rx: 8px !important;
      ry: 8px !important;
      padding: 3px 9px !important;
      opacity: 0.96 !important;
    }
    .edgeLabel span, .edgeLabel text, .edgeLabel div {
      color: #00FFA3 !important;
      fill: #00FFA3 !important;
      font-family: 'JetBrains Mono', monospace !important;
      font-size: 11.5px !important;
      font-weight: 600 !important;
    }
  `;

  const SHADOW_CSS_LIGHT = `
    @keyframes aryoPulseFlow {
      to { stroke-dashoffset: -28; }
    }
    svg {
      font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif !important;
      display: block !important;
      margin: 0 auto !important;
      width: auto !important;
      max-width: 100% !important;
      height: auto !important;
      padding: 6px !important;
    }
    .cluster rect {
      fill: rgba(241, 245, 249, 0.92) !important;
      stroke: #0284C7 !important;
      stroke-width: 1.5px !important;
      stroke-dasharray: 7 4 !important;
      rx: 12px !important;
      ry: 12px !important;
    }
    .cluster-label .nodeLabel, .cluster text, .cluster span {
      color: #0369A1 !important;
      fill: #0369A1 !important;
      font-weight: 700 !important;
      font-size: 13px !important;
      text-transform: uppercase !important;
    }
    .node rect, .node polygon, .node circle, .node path, .basic.label-container {
      fill: #FFFFFF !important;
      stroke: #0284C7 !important;
      stroke-width: 1.75px !important;
      rx: 10px !important;
      ry: 10px !important;
      filter: drop-shadow(0 4px 10px rgba(2, 132, 199, 0.12));
    }
    .node.aryo-node-threat rect, .node.aryo-node-threat polygon, .node.aryo-node-threat path {
      fill: #FFF1F2 !important;
      stroke: #E11D48 !important;
      stroke-width: 2px !important;
    }
    .node.aryo-node-kernel rect, .node.aryo-node-kernel polygon, .node.aryo-node-kernel path {
      fill: #ECFDF5 !important;
      stroke: #059669 !important;
      stroke-width: 1.85px !important;
    }
    .node.aryo-node-amber rect, .node.aryo-node-amber polygon, .node.aryo-node-amber path {
      fill: #FFFBEB !important;
      stroke: #D97706 !important;
      stroke-width: 1.75px !important;
    }
    .node .label, .nodeLabel, .node text, span.nodeLabel, foreignObject div {
      color: #0F172A !important;
      fill: #0F172A !important;
      font-weight: 600 !important;
      font-size: 13.5px !important;
    }
    .edgePath .path, .flowchart-link {
      stroke: #0284C7 !important;
      stroke-width: 2px !important;
      stroke-dasharray: 8 6 !important;
      animation: aryoPulseFlow 1.35s linear infinite !important;
    }
    .marker, marker path {
      fill: #0284C7 !important;
      stroke: #0284C7 !important;
    }
    .edgeLabel, .edgeLabel rect, .labelBkg {
      background-color: #E0F2FE !important;
      fill: #E0F2FE !important;
      border: 1px solid #0284C7 !important;
      border-radius: 999px !important;
      padding: 2px 8px !important;
    }
    .edgeLabel span, .edgeLabel text, .edgeLabel div {
      color: #0369A1 !important;
      fill: #0369A1 !important;
      font-family: 'JetBrains Mono', monospace !important;
      font-size: 11.5px !important;
      font-weight: 600 !important;
    }
  `;

  function autoscaleMermaidSvg(svg) {
    if (svg.dataset.aryoScaled === "1") return;
    const vb = svg.viewBox && svg.viewBox.baseVal;
    const nodeCount = svg.querySelectorAll(".node").length;
    if (vb && vb.width > 0 && vb.height > 0) {
      const vw = vb.width;
      const vh = vb.height;
      // Case 1: Large / Multi-Component Architecture Diagrams (e.g. 15-Component 5-Tier Topology or >= 8 nodes or wide viewBox)
      if (nodeCount >= 8 || vw >= 760) {
        svg.style.width = "100%";
        svg.style.maxWidth = "100%";
        svg.style.maxHeight = "780px";
        svg.style.height = "auto";
      }
      // Case 2: Narrow Single-Column Vertical Flowcharts (e.g. 3 to 7 stacked vertical boxes)
      else if (vh > vw * 0.9) {
        const targetMaxW = Math.min(Math.round(vw * 0.85), 540);
        svg.style.maxWidth = targetMaxW + "px";
        svg.style.maxHeight = "500px";
        svg.style.width = "auto";
        svg.style.height = "auto";
      }
      // Case 3: Medium Horizontal Flowcharts
      else {
        const targetMaxW = Math.min(Math.round(vw * 0.95), 980);
        svg.style.maxWidth = targetMaxW + "px";
        svg.style.maxHeight = "540px";
        svg.style.width = "auto";
        svg.style.height = "auto";
      }
      svg.dataset.aryoScaled = "1";
    }
  }

  function injectSvgGradients(svg) {
    if (svg.querySelector("#aryoGradCyan")) return;
    const ns = "http://www.w3.org/2000/svg";
    let defs = svg.querySelector("defs");
    if (!defs) {
      defs = document.createElementNS(ns, "defs");
      svg.insertBefore(defs, svg.firstChild);
    }
    defs.insertAdjacentHTML("beforeend", `
      <linearGradient id="aryoGradCyan" x1="0%" y1="0%" x2="100%" y2="100%">
        <stop offset="0%" stop-color="#111C2D" />
        <stop offset="100%" stop-color="#0A0E17" />
      </linearGradient>
      <linearGradient id="aryoGradThreat" x1="0%" y1="0%" x2="100%" y2="100%">
        <stop offset="0%" stop-color="#2A0F1D" />
        <stop offset="100%" stop-color="#12080E" />
      </linearGradient>
      <linearGradient id="aryoGradKernel" x1="0%" y1="0%" x2="100%" y2="100%">
        <stop offset="0%" stop-color="#0B2621" />
        <stop offset="100%" stop-color="#081312" />
      </linearGradient>
      <linearGradient id="aryoGradAmber" x1="0%" y1="0%" x2="100%" y2="100%">
        <stop offset="0%" stop-color="#291E0B" />
        <stop offset="100%" stop-color="#120E07" />
      </linearGradient>
    `);
  }

  function classifySemanticNodes(svg) {
    const threatRe = /attack|adversar|spoof|exploit|hostile|flood|malware|breach|zero-day|tamper|eavesdrop|poison|hijack|fdia/i;
    const kernelRe = /verified|safe|pass|certif|ebpf|xdp|cbf|nagumo|rk4|tpm|air-gap|airgap|drop|latch|veto|enclave|pqc|ml-kem|stark|guard|sentinel/i;
    const amberRe = /forge|bus [a-d]|shm|umem|ring|sensor|telemetry|dma|nic|plc|camera|rtsp/i;

    svg.querySelectorAll(".node").forEach((node) => {
      const txt = (node.textContent || "").trim();
      node.classList.remove("aryo-node-threat", "aryo-node-kernel", "aryo-node-amber");
      if (threatRe.test(txt)) {
        node.classList.add("aryo-node-threat");
      } else if (kernelRe.test(txt)) {
        node.classList.add("aryo-node-kernel");
      } else if (amberRe.test(txt)) {
        node.classList.add("aryo-node-amber");
      }
    });
  }

  function attachInteractiveToolbar(el, svg) {
    if (el.parentElement && el.parentElement.classList.contains("aryo-mermaid-wrapper")) {
      return;
    }
    const wrapper = document.createElement("div");
    wrapper.className = "aryo-mermaid-wrapper";
    el.parentNode.insertBefore(wrapper, el);

    const toolbar = document.createElement("div");
    toolbar.className = "aryo-mermaid-toolbar";
    toolbar.innerHTML = `
      <div class="aryo-mermaid-badge">
        <span class="aryo-mermaid-dot"></span>
        <span>ARYORITHM CYBER-SCHEMATIC</span>
      </div>
      <div class="aryo-mermaid-controls">
        <button type="button" class="aryo-m-btn" data-act="out" title="Zoom Out">&minus;</button>
        <span class="aryo-m-zoom-lbl">100%</span>
        <button type="button" class="aryo-m-btn" data-act="in" title="Zoom In">&#43;</button>
        <button type="button" class="aryo-m-btn" data-act="fit" title="Fit Diagram to Full Page Width">&#x2194; Fit Page</button>
        <button type="button" class="aryo-m-btn" data-act="reset" title="Reset Default Size">Reset</button>
        <button type="button" class="aryo-m-btn" data-act="expand" title="Toggle Fullscreen View">&#x26F6;</button>
      </div>
    `;

    wrapper.appendChild(toolbar);
    wrapper.appendChild(el);

    let scale = 1.0;
    const lbl = toolbar.querySelector(".aryo-m-zoom-lbl");

    function applyZoom() {
      const targetSvg = (el.__aryoShadowRoot || el.shadowRoot || el).querySelector("svg");
      if (targetSvg) {
        targetSvg.style.transform = `scale(${scale})`;
        targetSvg.style.transformOrigin = "top center";
        targetSvg.style.transition = "transform 0.18s ease";
      }
      lbl.textContent = `${Math.round(scale * 100)}%`;
    }

    toolbar.addEventListener("click", (e) => {
      const btn = e.target.closest(".aryo-m-btn");
      if (!btn) return;
      const act = btn.getAttribute("data-act");
      const targetSvg = (el.__aryoShadowRoot || el.shadowRoot || el).querySelector("svg");
      const fitBtn = toolbar.querySelector('[data-act="fit"]');
      if (act === "in") {
        scale = Math.min(2.5, +(scale + 0.15).toFixed(2));
        applyZoom();
      } else if (act === "out") {
        scale = Math.max(0.5, +(scale - 0.15).toFixed(2));
        applyZoom();
      } else if (act === "fit") {
        const isFit = wrapper.classList.toggle("aryo-mermaid-fit");
        if (fitBtn) fitBtn.classList.toggle("aryo-m-btn-active", isFit);
        if (targetSvg) {
          if (isFit) {
            scale = 1.0;
            targetSvg.style.transform = "scale(1)";
            targetSvg.style.width = "100%";
            targetSvg.style.maxWidth = "100%";
            targetSvg.style.maxHeight = "none";
            lbl.textContent = "FIT";
          } else {
            targetSvg.dataset.aryoScaled = "0";
            autoscaleMermaidSvg(targetSvg);
            lbl.textContent = "100%";
          }
        }
      } else if (act === "reset") {
        scale = 1.0;
        wrapper.classList.remove("aryo-mermaid-fit");
        if (fitBtn) fitBtn.classList.remove("aryo-m-btn-active");
        if (targetSvg) {
          targetSvg.dataset.aryoScaled = "0";
          autoscaleMermaidSvg(targetSvg);
        }
        applyZoom();
      } else if (act === "expand") {
        wrapper.classList.toggle("aryo-mermaid-fullscreen");
      }
    });
  }

  function enhanceAllMermaidDiagrams() {
    const isLight = document.body && document.body.getAttribute("data-md-color-scheme") === "default";
    const cssText = isLight ? SHADOW_CSS_LIGHT : SHADOW_CSS_DARK;

    document.querySelectorAll(".mermaid").forEach((el) => {
      const root = el.__aryoShadowRoot || el.shadowRoot || el;
      const svg = root.querySelector("svg");
      if (!svg) return;

      autoscaleMermaidSvg(svg);
      injectSvgGradients(svg);
      classifySemanticNodes(svg);

      let styleEl = root.querySelector("#aryo-mermaid-custom-style");
      if (!styleEl) {
        styleEl = document.createElement("style");
        styleEl.id = "aryo-mermaid-custom-style";
        root.appendChild(styleEl);
      }
      if (styleEl.textContent !== cssText) {
        styleEl.textContent = cssText;
      }

      attachInteractiveToolbar(el, svg);
    });
  }

  const observer = new MutationObserver(() => {
    enhanceAllMermaidDiagrams();
  });

  function syncPage() {
    const activeLink = document.querySelector(".md-sidebar--primary .md-nav__link--active");
    if (activeLink) {
      activeLink.scrollIntoView({ block: "nearest", behavior: "smooth" });
    }
    if (window.MathJax && window.MathJax.typesetPromise) {
      window.MathJax.typesetPromise();
    }
    enhanceAllMermaidDiagrams();
    setTimeout(enhanceAllMermaidDiagrams, 120);
    setTimeout(enhanceAllMermaidDiagrams, 400);
    setTimeout(enhanceAllMermaidDiagrams, 1000);
  }

  document.addEventListener("DOMContentLoaded", () => {
    observer.observe(document.body, {
      childList: true,
      subtree: true,
      attributes: true,
      attributeFilter: ["data-md-color-scheme"]
    });
    syncPage();
  });

  if (typeof document$ !== "undefined") {
    document$.subscribe(() => {
      syncPage();
    });
  }
})();
