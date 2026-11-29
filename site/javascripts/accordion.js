// Instant-Navigation-Aware Sidebar Accordion & Scroll Sync
(function () {
  // 1. Event delegation on document so it survives navigation.instant DOM swaps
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

  // 2. Smoothly center active navigation item inside the sidebar after instant page swap
  function syncActiveSidebarLink() {
    const activeLink = document.querySelector(".md-sidebar--primary .md-nav__link--active");
    if (activeLink) {
      activeLink.scrollIntoView({ block: "nearest", behavior: "smooth" });
    }
    if (window.MathJax && window.MathJax.typesetPromise) {
      window.MathJax.typesetPromise();
    }
  }

  if (typeof document$ !== "undefined") {
    document$.subscribe(() => {
      syncActiveSidebarLink();
    });
  } else {
    document.addEventListener("DOMContentLoaded", syncActiveSidebarLink);
  }
})();
