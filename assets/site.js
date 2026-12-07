(function () {
  "use strict";

  const lightbox = document.getElementById("lightbox");
  if (lightbox) {
    const lightboxImg = lightbox.querySelector("img");
    document.addEventListener("click", function (e) {
      const link = e.target.closest(".figure-zoom");
      if (!link) return;
      e.preventDefault();
      lightboxImg.src = link.getAttribute("href");
      lightboxImg.alt = (link.querySelector("img") || {}).alt || "";
      lightbox.hidden = false;
    });
    lightbox.addEventListener("click", function () { lightbox.hidden = true; });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape") lightbox.hidden = true;
    });
  }

  const sidebar = document.getElementById("sidebar");
  const sidebarToggle = document.getElementById("sidebarToggle");
  const sidebarBackdrop = document.getElementById("sidebarBackdrop");
  function setSidebar(open) {
    if (!sidebar) return;
    sidebar.classList.toggle("is-open", open);
    if (sidebarBackdrop) sidebarBackdrop.classList.toggle("is-open", open);
    if (sidebarToggle) sidebarToggle.setAttribute("aria-expanded", String(open));
  }
  if (sidebarToggle) {
    sidebarToggle.addEventListener("click", function () {
      setSidebar(!sidebar.classList.contains("is-open"));
    });
  }
  if (sidebarBackdrop) {
    sidebarBackdrop.addEventListener("click", function () { setSidebar(false); });
  }
  if (sidebar) {
    sidebar.addEventListener("click", function (e) {
      if (e.target.closest(".toc-link")) setSidebar(false);
    });
  }

  document.addEventListener("click", function (e) {
    const btn = e.target.closest("[data-copy-code]");
    if (!btn) return;
    const code = btn.parentElement.querySelector("code");
    if (!code) return;
    navigator.clipboard.writeText(code.textContent).then(function () {
      const prev = btn.textContent;
      btn.textContent = "Copied";
      setTimeout(function () { btn.textContent = prev; }, 1400);
    });
  });

  document.addEventListener("click", function (e) {
    const sp = e.target.closest(".spoiler");
    if (sp) sp.classList.toggle("is-revealed");
  });

  const tocFilter = document.getElementById("tocFilter");
  const tocItems = Array.from(document.querySelectorAll(".toc-item"));
  if (tocFilter && tocItems.length) {
    tocFilter.addEventListener("input", function () {
      const q = tocFilter.value.trim().toLowerCase();
      tocItems.forEach(function (li) {
        const hay = li.getAttribute("data-toc-text") || "";
        li.classList.toggle("is-hidden", Boolean(q) && !hay.includes(q));
      });
    });
  }

  const pageSearch = document.getElementById("pageSearch");
  const pageSearchStatus = document.getElementById("pageSearchStatus");
  const sections = Array.from(document.querySelectorAll(".guide-section"));
  if (pageSearch && sections.length) {
    const sectionIndex = sections.map(function (el) {
      return {
        el: el,
        id: el.id,
        text: (el.textContent || "").toLowerCase(),
      };
    });
    const tocById = new Map();
    document.querySelectorAll(".toc-link").forEach(function (a) {
      tocById.set(a.getAttribute("data-section-id"), a.parentElement);
    });

    pageSearch.addEventListener("input", function () {
      const q = pageSearch.value.trim().toLowerCase();
      if (!q) {
        sectionIndex.forEach(function (s) {
          s.el.classList.remove("is-filtered-out");
          const li = tocById.get(s.id);
          if (li) li.classList.remove("is-hidden");
        });
        if (pageSearchStatus) pageSearchStatus.textContent = "";
        return;
      }
      const terms = q.split(/\s+/).filter(Boolean);
      let shown = 0;
      sectionIndex.forEach(function (s) {
        const match = terms.every(function (t) { return s.text.includes(t); });
        s.el.classList.toggle("is-filtered-out", !match);
        const li = tocById.get(s.id);
        if (li) li.classList.toggle("is-hidden", !match);
        if (match) shown++;
      });
      if (pageSearchStatus) {
        pageSearchStatus.textContent = shown + " of " + sections.length + " sections";
      }
    });
  }

  let setActiveSection = function () {};
  if (sections.length) {
    const tocLinks = new Map();
    document.querySelectorAll(".toc-link").forEach(function (a) {
      tocLinks.set(a.getAttribute("data-section-id"), a);
    });
    const siteHeader = document.querySelector(".site-header");
    let activeLink = null;
    let scrollSpyLockUntil = 0;
    let scrollRaf = 0;

    setActiveSection = function (id, lock) {
      const link = tocLinks.get(id);
      if (link && link !== activeLink) {
        if (activeLink) activeLink.classList.remove("is-active");
        link.classList.add("is-active");
        activeLink = link;
      }
      if (lock) {
        scrollSpyLockUntil = Date.now() + 200;
      }
    };

    function updateActiveSection() {
      scrollRaf = 0;
      if (Date.now() < scrollSpyLockUntil) return;
      const visibleSections = sections.filter(function (sec) {
        return !sec.classList.contains("is-filtered-out");
      });
      if (!visibleSections.length) return;

      const headerH = siteHeader ? siteHeader.getBoundingClientRect().height : 52;
      const htmlScrollPad = parseFloat(window.getComputedStyle(document.documentElement).scrollPaddingTop) || 0;
      const secScrollMargin = parseFloat(window.getComputedStyle(visibleSections[0]).scrollMarginTop) || 0;
      const offset = Math.max(headerH + 40, htmlScrollPad + secScrollMargin + 16);
      let current = visibleSections[0];
      if (window.scrollY + window.innerHeight >= document.documentElement.scrollHeight - 2) {
        current = visibleSections[visibleSections.length - 1];
      } else {
        for (let i = 0; i < visibleSections.length; i++) {
          if (visibleSections[i].getBoundingClientRect().top <= offset) {
            current = visibleSections[i];
          } else {
            break;
          }
        }
      }
      setActiveSection(current.id, false);
    }

    document.addEventListener("click", function (e) {
      const link = e.target.closest(".toc-link");
      if (!link) return;
      const id = link.getAttribute("data-section-id");
      if (id) setActiveSection(id, true);
    });

    window.addEventListener("scroll", function () {
      if (!scrollRaf) {
        scrollRaf = window.requestAnimationFrame(updateActiveSection);
      }
    }, { passive: true });

    updateActiveSection();
  }

  const backToTop = document.getElementById("backToTop");
  if (backToTop) {
    window.addEventListener("scroll", function () {
      backToTop.classList.toggle("is-visible", window.scrollY > 500);
    }, { passive: true });
    backToTop.addEventListener("click", function () {
      window.scrollTo({ top: 0, behavior: "smooth" });
    });
  }

  const globalSearch = document.getElementById("globalSearch");
  const globalResults = document.getElementById("globalSearchResults");
  if (globalSearch && globalResults && Array.isArray(window.TTT_SEARCH_INDEX)) {
    const idx = window.TTT_SEARCH_INDEX;
    function escapeHtml(s) {
      return s.replace(/[&<>"]/g, function (c) {
        return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c];
      });
    }
    globalSearch.addEventListener("input", function () {
      const q = globalSearch.value.trim().toLowerCase();
      if (!q) {
        globalResults.hidden = true;
        globalResults.innerHTML = "";
        return;
      }
      const terms = q.split(/\s+/).filter(Boolean);
      const scored = [];
      for (let i = 0; i < idx.length; i++) {
        const item = idx[i];
        const titleL = item.title.toLowerCase();
        const secL = (item.sectionTitle || "").toLowerCase();
        const textL = item.text.toLowerCase();
        if (!terms.every(function (t) { return titleL.includes(t) || secL.includes(t) || textL.includes(t); })) {
          continue;
        }
        let score = 0;
        terms.forEach(function (t) {
          if (titleL === t) score += 100;
          else if (titleL.includes(t)) score += 30;
          if (secL.includes(t)) score += 12;
          if (textL.includes(t)) score += 5;
        });
        if (titleL === q) score += 120;
        else if (titleL.includes(q)) score += 40;
        if (item.kind === "entry") score += 3;
        scored.push({ item: item, score: score });
      }
      scored.sort(function (a, b) { return b.score - a.score; });
      const top = scored.slice(0, 20);
      if (!top.length) {
        globalResults.innerHTML = '<div class="search-empty">No matching sections found.</div>';
        globalResults.hidden = false;
        return;
      }
      globalResults.innerHTML = top.map(function (entry) {
        const it = entry.item;
        const pos = it.text.toLowerCase().indexOf(terms[0]);
        const start = pos > 40 ? pos - 40 : 0;
        const snippet = (start > 0 ? "..." : "") + it.text.slice(start, start + 150) + (it.text.length > start + 150 ? "..." : "");
        const meta = it.guideTitle + (it.sectionTitle ? " \u203a " + it.sectionTitle : "");
        const href = it.guide + ".html?hl=" + encodeURIComponent(q) + "#" + it.id;
        return (
          '<a class="search-result-item" href="' + href + '">' +
          '<div class="search-result-meta">' + escapeHtml(meta) + "</div>" +
          '<div class="search-result-title">' + escapeHtml(it.title) + "</div>" +
          '<div class="search-result-snippet">' + escapeHtml(snippet) + "</div>" +
          "</a>"
        );
      }).join("");
      globalResults.hidden = false;
    });

    document.addEventListener("click", function (e) {
      if (!e.target.closest(".global-search-wrap")) {
        globalResults.hidden = true;
      }
    });
  }

  document.addEventListener("keydown", function (e) {
    if (e.key !== "/" || e.ctrlKey || e.metaKey || e.altKey) return;
    const tag = (document.activeElement && document.activeElement.tagName) || "";
    if (tag === "INPUT" || tag === "TEXTAREA") return;
    const target = document.getElementById("globalSearch") || document.getElementById("pageSearch");
    if (target) {
      e.preventDefault();
      target.focus();
    }
  });

  let activeTargetEl = null;
  function getHashTarget() {
    const raw = window.location.hash.slice(1);
    if (!raw) return null;
    try {
      return document.getElementById(decodeURIComponent(raw));
    } catch (_) {
      return document.getElementById(raw);
    }
  }

  function highlightAnchor() {
    if (activeTargetEl) {
      activeTargetEl.classList.remove("is-target-highlight");
      activeTargetEl = null;
    }
    const target = getHashTarget();
    if (!target) return null;
    target.classList.add("is-target-highlight");
    activeTargetEl = target;
    const isSpecific = target.matches("tr, .sub-heading");
    target.scrollIntoView({ behavior: "auto", block: isSpecific ? "center" : "start" });
    const sec = target.closest(".guide-section");
    if (sec && sec.id) setActiveSection(sec.id, true);
    return target;
  }

  function escapeRegExp(s) {
    return s.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
  }

  function applyUrlHighlights(target) {
    const params = new URLSearchParams(window.location.search);
    const hl = (params.get("hl") || params.get("highlight") || "").trim();
    if (!hl) return;

    let scope = document.getElementById("guideContent");
    if (target) {
      if (target.matches("tr, .guide-section")) {
        scope = target;
      } else {
        scope = target.closest(".guide-section") || scope;
      }
    }
    if (!scope) return;

    const rawTerms = hl.split(/\s+/).filter(function (t) { return t.length >= 2; });
    const patterns = [];
    if (hl.length >= 2) patterns.push(escapeRegExp(hl));
    rawTerms.sort(function (a, b) { return b.length - a.length; }).forEach(function (t) {
      const esc = escapeRegExp(t);
      if (patterns.indexOf(esc) === -1) patterns.push(esc);
    });
    if (!patterns.length) return;

    const regex = new RegExp("(" + patterns.join("|") + ")", "gi");
    const walker = document.createTreeWalker(scope, NodeFilter.SHOW_TEXT, {
      acceptNode: function (node) {
        if (!node.nodeValue || !node.nodeValue.trim()) return NodeFilter.FILTER_REJECT;
        const parent = node.parentElement;
        if (!parent) return NodeFilter.FILTER_REJECT;
        if (parent.closest("script, style, mark, button, .anchor-link")) return NodeFilter.FILTER_REJECT;
        return NodeFilter.FILTER_ACCEPT;
      }
    });

    const textNodes = [];
    let current;
    while ((current = walker.nextNode())) {
      textNodes.push(current);
    }

    let firstMark = null;
    let markCount = 0;
    const MAX_MARKS = 80;

    for (let i = 0; i < textNodes.length && markCount < MAX_MARKS; i++) {
      const node = textNodes[i];
      const text = node.nodeValue;
      regex.lastIndex = 0;
      if (!regex.test(text)) continue;

      regex.lastIndex = 0;
      const frag = document.createDocumentFragment();
      let lastIdx = 0;
      let match;
      while ((match = regex.exec(text)) !== null && markCount < MAX_MARKS) {
        if (match.index > lastIdx) {
          frag.appendChild(document.createTextNode(text.slice(lastIdx, match.index)));
        }
        const mark = document.createElement("mark");
        mark.className = "url-highlight";
        mark.textContent = match[0];
        frag.appendChild(mark);
        if (!firstMark) firstMark = mark;
        markCount++;
        lastIdx = match.index + match[0].length;
        if (match[0].length === 0) break;
      }
      if (lastIdx < text.length) {
        frag.appendChild(document.createTextNode(text.slice(lastIdx)));
      }
      node.parentNode.replaceChild(frag, node);
    }

    if (firstMark && (!target || target.matches(".guide-section"))) {
      firstMark.scrollIntoView({ behavior: "auto", block: "center" });
    }
  }

  if (document.body.classList.contains("page-guide")) {
    const initialTarget = highlightAnchor();
    applyUrlHighlights(initialTarget);
    window.addEventListener("hashchange", highlightAnchor);
  }
})();
