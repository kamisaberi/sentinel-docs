// Instant-Navigation-Aware Sidebar Accordion, Scroll Sync & Mermaid Shadow-DOM Cyber Theme
(function () {
  // 1. Single-open accordion behavior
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

  // 2. Inject Aryorithm Sovereign Cyber-Defense CSS directly into Mermaid Shadow DOMs (or inline SVGs)
  const ARYO_MERMAID_SHADOW_CSS_DARK = `
    svg {
      font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif !important;
    }
    .node rect, .node polygon, .node circle, .node path, .basic.label-container {
      fill: #0D111A !important;
      stroke: #00E5FF !important;
      stroke-width: 1.6px !important;
      rx: 8px !important;
      ry: 8px !important;
      filter: drop-shadow(0 4px 10px rgba(0, 229, 255, 0.14));
    }
    .node .label, .nodeLabel, .node text, span.nodeLabel {
      color: #F0F4F8 !important;
      fill: #F0F4F8 !important;
      font-weight: 600 !important;
      font-size: 13.5px !important;
    }
    .cluster rect {
      fill: rgba(7, 9, 14, 0.78) !important;
      stroke: #00FFA3 !important;
      stroke-width: 1.4px !important;
      stroke-dasharray: 6 4 !important;
      rx: 12px !important;
      ry: 12px !important;
    }
    .cluster-label .nodeLabel, .cluster text, .cluster span {
      color: #00FFA3 !important;
      fill: #00FFA3 !important;
      font-weight: 700 !important;
      letter-spacing: 0.03em !important;
    }
    .edgePath .path, .flowchart-link {
      stroke: #00E5FF !important;
      stroke-width: 1.8px !important;
    }
    .marker, marker path {
      fill: #00E5FF !important;
      stroke: #00E5FF !important;
    }
    .edgeLabel, .edgeLabel rect, .labelBkg {
      background-color: #05070B !important;
      fill: #05070B !important;
      color: #00FFA3 !important;
      border-radius: 6px !important;
      padding: 2px 6px !important;
    }
    .edgeLabel span, .edgeLabel text {
      color: #00FFA3 !important;
      fill: #00FFA3 !important;
      font-family: 'JetBrains Mono', monospace !important;
      font-size: 12px !important;
      font-weight: 600 !important;
    }
  `;

  const ARYO_MERMAID_SHADOW_CSS_LIGHT = `
    svg {
      font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif !important;
    }
    .node rect, .node polygon, .node circle, .node path, .basic.label-container {
      fill: #FFFFFF !important;
      stroke: #0284C7 !important;
      stroke-width: 1.6px !important;
      rx: 8px !important;
      ry: 8px !important;
      filter: drop-shadow(0 3px 8px rgba(2, 132, 199, 0.12));
    }
    .node .label, .nodeLabel, .node text, span.nodeLabel {
      color: #0F172A !important;
      fill: #0F172A !important;
      font-weight: 600 !important;
      font-size: 13.5px !important;
    }
    .cluster rect {
      fill: rgba(241, 245, 249, 0.85) !important;
      stroke: #0284C7 !important;
      stroke-width: 1.4px !important;
      stroke-dasharray: 6 4 !important;
      rx: 12px !important;
      ry: 12px !important;
    }
    .cluster-label .nodeLabel, .cluster text, .cluster span {
      color: #0369A1 !important;
      fill: #0369A1 !important;
      font-weight: 700 !important;
    }
    .edgePath .path, .flowchart-link {
      stroke: #0284C7 !important;
      stroke-width: 1.8px !important;
    }
    .marker, marker path {
      fill: #0284C7 !important;
      stroke: #0284C7 !important;
    }
    .edgeLabel, .edgeLabel rect, .labelBkg {
      background-color: #F1F5F9 !important;
      fill: #F1F5F9 !important;
      color: #0369A1 !important;
      border-radius: 6px !important;
    }
    .edgeLabel span, .edgeLabel text {
      color: #0369A1 !important;
      fill: #0369A1 !important;
      font-family: 'JetBrains Mono', monospace !important;
      font-size: 12px !important;
      font-weight: 600 !important;
    }
  `;

  function styleAllMermaidDiagrams() {
    const isLight = document.body && document.body.getAttribute("data-md-color-scheme") === "default";
    const cssText = isLight ? ARYO_MERMAID_SHADOW_CSS_LIGHT : ARYO_MERMAID_SHADOW_CSS_DARK;

    document.querySelectorAll(".mermaid").forEach((el) => {
      const root = el.shadowRoot || el;
      if (!root.querySelector("svg")) return;
      let styleEl = root.querySelector("#aryo-mermaid-custom-style");
      if (!styleEl) {
        styleEl = document.createElement("style");
        styleEl.id = "aryo-mermaid-custom-style";
        root.appendChild(styleEl);
      }
      if (styleEl.textContent !== cssText) {
        styleEl.textContent = cssText;
      }
    });
  }

  // Observe DOM & Shadow-DOM attachment as Mermaid renders asynchronously
  const observer = new MutationObserver(() => {
    styleAllMermaidDiagrams();
  });

  function syncPage() {
    const activeLink = document.querySelector(".md-sidebar--primary .md-nav__link--active");
    if (activeLink) {
      activeLink.scrollIntoView({ block: "nearest", behavior: "smooth" });
    }
    if (window.MathJax && window.MathJax.typesetPromise) {
      window.MathJax.typesetPromise();
    }
    styleAllMermaidDiagrams();
    setTimeout(styleAllMermaidDiagrams, 150);
    setTimeout(styleAllMermaidDiagrams, 500);
    setTimeout(styleAllMermaidDiagrams, 1200);
  }

  document.addEventListener("DOMContentLoaded", () => {
    observer.observe(document.body, { childList: true, subtree: true, attributes: true, attributeFilter: ["data-md-color-scheme"] });
    syncPage();
  });

  if (typeof document$ !== "undefined") {
    document$.subscribe(() => {
      syncPage();
    });
  }
})();
