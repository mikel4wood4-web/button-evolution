/* Interactive Website Template Controller + site-config.json customization hook */
(function () {
  const qs = (s, root = document) => root.querySelector(s);
  const qsa = (s, root = document) => Array.from(root.querySelectorAll(s));

  function showToast(msg) {
    const el = qs("#toast");
    if (!el) return;
    el.textContent = msg;
    el.classList.add("show");
    clearTimeout(showToast._t);
    showToast._t = setTimeout(() => el.classList.remove("show"), 2600);
  }

  // 1. Apply optional site-config.json overrides (used by the Design Agent)
  fetch("site-config.json")
    .then((r) => (r.ok ? r.json() : null))
    .then((cfg) => {
      if (!cfg) return;
      if (cfg.dir === "rtl" || cfg.dir === "ltr") {
        document.documentElement.dir = cfg.dir;
        const dirBtn = qs("#dir-toggle");
        if (dirBtn) dirBtn.textContent = cfg.dir === "rtl" ? "LTR" : "RTL";
      }
      if (cfg.colors) {
        Object.entries(cfg.colors).forEach(([k, v]) => {
          if (v) document.documentElement.style.setProperty(k, v);
        });
      }
      if (cfg.brandName) {
        qsa('[data-config="brand-name"]').forEach((n) => (n.textContent = cfg.brandName));
        qsa('[data-config="brand-mark"]').forEach((n) => (n.textContent = cfg.brandName.trim()[0].toUpperCase()));
      }
      if (cfg.heroTitle) {
        const el = qs('[data-config="hero-title"]');
        if (el) el.textContent = cfg.heroTitle;
      }
      if (cfg.heroSubtitle) {
        const el = qs('[data-config="hero-subtitle"]');
        if (el) el.textContent = cfg.heroSubtitle;
      }
      if (cfg.heroEyebrow) {
        const el = qs('[data-config="hero-eyebrow"]');
        if (el) el.textContent = cfg.heroEyebrow;
      }
      if (cfg.images) {
        Object.entries(cfg.images).forEach(([slot, src]) => {
          if (!src) return;
          const container = qs(`[data-image-slot="${slot}"]`);
          if (container) {
            container.innerHTML = `<img src="${src}" alt="${cfg.brandName || "Custom visual"} ${slot}" loading="lazy">`;
          }
        });
      }
    })
    .catch(() => {});

  // 2. Mobile Nav & RTL Toggle & Evolution Button Navigation
  const mobileBtn = qs("#mobile-menu-btn");
  const mainNav = qs("#main-nav");
  if (mobileBtn && mainNav) {
    mobileBtn.addEventListener("click", () => {
      const open = mainNav.classList.toggle("open");
      mobileBtn.setAttribute("aria-expanded", String(open));
    });
  }

  const dirToggle = qs("#dir-toggle");
  if (dirToggle) {
    dirToggle.addEventListener("click", () => {
      const next = document.documentElement.dir === "rtl" ? "ltr" : "rtl";
      document.documentElement.dir = next;
      dirToggle.textContent = next === "rtl" ? "LTR" : "RTL";
      showToast(`Direction switched to ${next.toUpperCase()}`);
    });
  }

  qsa("[data-nav]").forEach((btn) => {
    btn.addEventListener("click", () => {
      window.location.href = btn.getAttribute("data-nav");
    });
  });

  // 3. Home Page: Interactive Pricing Estimator
  const seatRange = qs("#seat-range");
  const seatCount = qs("#seat-count");
  const priceEl = qs("#estimated-price");
  const captionEl = qs("#price-caption");
  const tierBadge = qs("#plan-tier-badge");
  const billingBtns = qsa("[data-billing]");
  let billingMode = "monthly";

  function updateEstimate() {
    if (!seatRange || !priceEl) return;
    const seats = Number(seatRange.value);
    if (seatCount) seatCount.textContent = String(seats);
    const unit = billingMode === "yearly" ? 15 : 19;
    const total = seats * unit;
    priceEl.textContent = `$${total}`;
    if (captionEl) {
      captionEl.textContent =
        billingMode === "yearly"
          ? "per month · billed annually (20% saved)"
          : "per month · billed monthly";
    }
    if (tierBadge) {
      tierBadge.textContent = seats <= 5 ? "STARTER TIER" : seats <= 25 ? "GROWTH TIER" : "ENTERPRISE TIER";
    }
  }
  if (seatRange) {
    seatRange.addEventListener("input", updateEstimate);
    billingBtns.forEach((b) => {
      b.addEventListener("click", () => {
        billingMode = b.getAttribute("data-billing");
        billingBtns.forEach((x) => x.setAttribute("aria-pressed", String(x === b)));
        updateEstimate();
      });
    });
    updateEstimate();
  }

  // 4. Dashboard Page: Range Switcher, Chart Hover, Search/Filter, New Entry Modal
  const dashDataEl = qs("#dash-data");
  if (dashDataEl) {
    const dashData = JSON.parse(dashDataEl.textContent);
    const rangeBtns = qsa("[data-range]");
    const rangeBadge = qs("#active-range-badge");
    const chartReadout = qs("#chart-readout");
    const days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"];

    function bindChartHover() {
      qsa(".chart-bar").forEach((bar, i) => {
        bar.addEventListener("mouseenter", () => {
          if (chartReadout) chartReadout.textContent = `${days[i]} index: ${bar.dataset.value}% target capacity`;
        });
      });
    }
    bindChartHover();

    rangeBtns.forEach((btn) => {
      btn.addEventListener("click", () => {
        const range = btn.getAttribute("data-range");
        rangeBtns.forEach((x) => x.setAttribute("aria-pressed", String(x === btn)));
        const kpis = dashData.kpis[range] || [];
        qsa(".kpi-card").forEach((card, idx) => {
          if (!kpis[idx]) return;
          qs(".kpi-label", card).textContent = kpis[idx].label;
          qs(".kpi-value", card).textContent = kpis[idx].value;
          qs(".kpi-delta", card).textContent = kpis[idx].delta;
        });
        const series = dashData.chart_series[range] || [];
        qsa(".chart-bar").forEach((bar, idx) => {
          if (series[idx] === undefined) return;
          bar.style.height = `${series[idx]}%`;
          bar.dataset.value = String(series[idx]);
        });
        if (rangeBadge) rangeBadge.textContent = `LAST ${range.toUpperCase()}`;
        showToast(`Dashboard updated to ${range.toUpperCase()}`);
      });
    });

    const dashSearch = qs("#dash-search");
    const dashStatus = qs("#dash-status-filter");
    const dashTbody = qs("#dash-tbody");

    function filterTable() {
      if (!dashTbody) return;
      const q = (dashSearch ? dashSearch.value : "").trim().toLowerCase();
      const st = dashStatus ? dashStatus.value : "all";
      qsa("tr", dashTbody).forEach((row) => {
        const text = row.textContent.toLowerCase();
        const rowSt = row.getAttribute("data-status");
        const match = (!q || text.includes(q)) && (st === "all" || rowSt === st);
        row.style.display = match ? "" : "none";
      });
    }
    if (dashSearch) dashSearch.addEventListener("input", filterTable);
    if (dashStatus) dashStatus.addEventListener("change", filterTable);

    const modal = qs("#new-entry-modal");
    const openBtn = qs("#open-new-entry-btn");
    const closeBtn = qs("#close-new-entry-btn");
    const cancelBtn = qs("#cancel-new-entry-btn");
    const entryForm = qs("#new-entry-form");

    if (openBtn && modal) openBtn.addEventListener("click", () => modal.showModal());
    if (closeBtn && modal) closeBtn.addEventListener("click", () => modal.close());
    if (cancelBtn && modal) cancelBtn.addEventListener("click", () => modal.close());
    if (entryForm && modal && dashTbody) {
      entryForm.addEventListener("submit", (e) => {
        e.preventDefault();
        const name = qs("#entry-name").value.trim();
        const owner = qs("#entry-owner").value.trim();
        const status = qs("#entry-status").value;
        const metric = qs("#entry-metric").value.trim();
        if (!name || !owner || !metric) return;
        const id = `NEW-${Math.floor(100 + Math.random() * 899)}`;
        const tr = document.createElement("tr");
        tr.setAttribute("data-status", status);
        tr.innerHTML = `<td><strong>${id}</strong></td><td>${name}</td><td>${owner}</td><td><span class="status-pill status-${status}">${status}</span></td><td>${metric}</td><td class="muted">Just now</td>`;
        dashTbody.prepend(tr);
        entryForm.reset();
        modal.close();
        filterTable();
        showToast(`Added ${id} — ${name}`);
      });
    }
  }

  // 5. Login Page: Tabs, Validation, Password Toggle, Demo Fill, Forgot Modal
  const authForm = qs("#auth-form");
  if (authForm) {
    let authMode = "signin";
    const tabs = qsa("[data-auth-tab]");
    const nameField = qs("#name-field");
    const authHeading = qs("#auth-heading");
    const authMsg = qs("#auth-message");
    const pwInput = qs("#auth-password");
    const togglePw = qs("#toggle-pw-btn");
    const demoBtn = qs("#demo-fill-btn");
    const submitLabel = qs("#auth-submit-btn .be-label") || qs("#auth-submit-btn");

    tabs.forEach((t) => {
      t.addEventListener("click", () => {
        authMode = t.getAttribute("data-auth-tab");
        tabs.forEach((x) => x.setAttribute("aria-pressed", String(x === t)));
        if (nameField) nameField.style.display = authMode === "signup" ? "block" : "none";
        if (authHeading) authHeading.textContent = authMode === "signup" ? "Create your workspace account" : "Sign in to your account";
        if (submitLabel) submitLabel.textContent = authMode === "signup" ? "Create Account" : "Sign In to Workspace";
        if (authMsg) {
          authMsg.className = "form-msg";
          authMsg.textContent = "";
        }
      });
    });

    if (togglePw && pwInput) {
      togglePw.addEventListener("click", () => {
        const isPw = pwInput.type === "password";
        pwInput.type = isPw ? "text" : "password";
        togglePw.textContent = isPw ? "Hide" : "Show";
      });
    }

    if (demoBtn) {
      demoBtn.addEventListener("click", () => {
        if (qs("#auth-name")) qs("#auth-name").value = "Yazan Al-Mansoor";
        qs("#auth-email").value = "yazan@studio.dev";
        qs("#auth-password").value = "Design2026!";
        showToast("Demo credentials filled");
      });
    }

    authForm.addEventListener("submit", (e) => {
      e.preventDefault();
      const email = qs("#auth-email").value.trim();
      const pw = pwInput.value;
      const name = qs("#auth-name") ? qs("#auth-name").value.trim() : "";

      if (authMode === "signup" && name.length < 2) {
        authMsg.className = "form-msg error";
        authMsg.textContent = "Please enter your full name to create an account.";
        return;
      }
      if (!email || !email.includes("@") || !email.includes(".")) {
        authMsg.className = "form-msg error";
        authMsg.textContent = "Please enter a valid work email address.";
        return;
      }
      if (pw.length < 6) {
        authMsg.className = "form-msg error";
        authMsg.textContent = "Password must be at least 6 characters long.";
        return;
      }
      authMsg.className = "form-msg success";
      authMsg.innerHTML =
        authMode === "signup"
          ? `Account created for <strong>${email}</strong>. <a href="dashboard.html" style="text-decoration:underline;">Open Dashboard →</a>`
          : `Signed in as <strong>${email}</strong>. <a href="dashboard.html" style="text-decoration:underline;">Open Dashboard →</a>`;
      showToast(authMode === "signup" ? "Account created successfully" : "Signed in successfully");
    });

    const forgotModal = qs("#forgot-modal");
    const forgotBtn = qs("#forgot-pw-btn");
    const closeForgot = qs("#close-forgot-btn");
    const cancelForgot = qs("#cancel-forgot-btn");
    const forgotForm = qs("#forgot-form");
    if (forgotBtn && forgotModal) forgotBtn.addEventListener("click", () => forgotModal.showModal());
    if (closeForgot && forgotModal) closeForgot.addEventListener("click", () => forgotModal.close());
    if (cancelForgot && forgotModal) cancelForgot.addEventListener("click", () => forgotModal.close());
    if (forgotForm && forgotModal) {
      forgotForm.addEventListener("submit", (e) => {
        e.preventDefault();
        forgotModal.close();
        showToast("Password reset link sent");
      });
    }
  }

  // 6. Cards Page: Filter, Search, Saved Favorites, Detail Modal
  const cardsGrid = qs("#cards-grid");
  if (cardsGrid) {
    const slug = document.documentElement.getAttribute("data-template") || "tpl";
    const storageKey = `be_saved_${slug}`;
    let saved = new Set(JSON.parse(localStorage.getItem(storageKey) || "[]"));
    const savedNum = qs("#saved-count-num");
    let activeCat = "all";
    const cardsSearch = qs("#cards-search");
    const filterBtns = qsa(".card-filter-btn");

    function syncSavedUI() {
      if (savedNum) savedNum.textContent = String(saved.size);
      qsa(".fav-btn").forEach((btn) => {
        const on = saved.has(btn.dataset.favId);
        btn.setAttribute("aria-pressed", String(on));
        btn.textContent = on ? "★" : "☆";
      });
    }
    syncSavedUI();

    qsa(".fav-btn").forEach((btn) => {
      btn.addEventListener("click", () => {
        const id = btn.dataset.favId;
        if (saved.has(id)) saved.delete(id);
        else saved.add(id);
        localStorage.setItem(storageKey, JSON.stringify(Array.from(saved)));
        syncSavedUI();
        showToast(saved.has(id) ? "Saved to favorites" : "Removed from favorites");
      });
    });

    function filterCards() {
      const q = (cardsSearch ? cardsSearch.value : "").trim().toLowerCase();
      qsa(".interactive-card", cardsGrid).forEach((card) => {
        const cat = card.getAttribute("data-category");
        const txt = card.textContent.toLowerCase();
        const ok = (activeCat === "all" || cat === activeCat) && (!q || txt.includes(q));
        card.style.display = ok ? "" : "none";
      });
    }

    filterBtns.forEach((btn) => {
      btn.addEventListener("click", () => {
        activeCat = btn.getAttribute("data-filter");
        filterBtns.forEach((x) => x.setAttribute("aria-pressed", String(x === btn)));
        filterCards();
      });
    });
    if (cardsSearch) cardsSearch.addEventListener("input", filterCards);

    const detailModal = qs("#card-detail-modal");
    const closeD1 = qs("#close-detail-btn");
    const closeD2 = qs("#close-detail-btn-2");
    qsa(".quick-view-btn").forEach((btn) => {
      btn.addEventListener("click", () => {
        const card = btn.closest(".interactive-card");
        if (!card || !detailModal) return;
        qs("#detail-modal-title").textContent = card.dataset.title;
        qs("#detail-modal-desc").textContent = card.dataset.desc;
        qs("#detail-modal-price").textContent = card.dataset.price;
        qs("#detail-modal-meta").textContent = card.dataset.meta;
        detailModal.showModal();
      });
    });
    if (closeD1 && detailModal) closeD1.addEventListener("click", () => detailModal.close());
    if (closeD2 && detailModal) closeD2.addEventListener("click", () => detailModal.close());
  }
})();
