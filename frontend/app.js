const $ = (s) => document.querySelector(s);
const inr = (n) => (n == null ? "Price not available" : "₹" + Number(n).toLocaleString("en-IN"));
const esc = (s) => String(s ?? "").replace(/[&<>"']/g, (c) =>
  ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
const safeUrl = (u) => (/^https:\/\//i.test(u || "") ? esc(u) : null);
const stars = (n) => { const k = Math.max(0, Math.min(5, Math.round(n || 0))); return "★".repeat(k) + "☆".repeat(5 - k); };

async function api(path, body) {
  const r = await fetch(path, body ? {
    method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(body),
  } : undefined);
  if (!r.ok) {
    const detail = (await r.json().catch(() => ({}))).detail;
    const msg = Array.isArray(detail) ? detail.map((d) => `${d.loc?.slice(-1)[0] ?? ""}: ${d.msg}`).join("; ") : detail;
    throw new Error(msg || r.statusText);
  }
  return r.json();
}

function go(step) {
  document.querySelectorAll("#view-compare .step").forEach((s) => s.classList.add("hidden"));
  $(`#step-${step}`).classList.remove("hidden");
  document.querySelectorAll(".steps li").forEach((li) =>
    li.classList.toggle("active", Number(li.dataset.step) <= step));
  window.scrollTo({ top: 0, behavior: "smooth" });
}
document.querySelectorAll("[data-go]").forEach((b) => b.onclick = () => go(Number(b.dataset.go)));

// ---------- categories ----------
let allCats = [];
function fillCategories(sel) {
  const groups = {};
  allCats.forEach((c) => (groups[c.group || "Other"] ||= []).push(c));
  sel.innerHTML = `<option value="">Choose a category…</option>` + Object.entries(groups).map(([g, cs]) =>
    `<optgroup label="${esc(g)}">${cs.map((c) => `<option value="${esc(c.id)}">${esc(c.name)}</option>`).join("")}</optgroup>`).join("");
}
function fillSubs(catSel, subSel) {
  const cat = allCats.find((c) => c.id === catSel.value);
  subSel.disabled = !cat;
  subSel.innerHTML = cat
    ? `<option value="">Choose a sub-category…</option>` + cat.subcategories.map((s) => `<option>${esc(s)}</option>`).join("")
    : `<option value="">Choose a category first</option>`;
}
async function loadCategories() {
  allCats = (await api("/api/categories")).categories;
  fillCategories($("#category-select"));
  const cities = (await api("/api/cities")).cities;
  $("#city-select").innerHTML = `<option value="">All India</option>` + cities.map((c) => `<option>${esc(c)}</option>`).join("");
}

let specState = { entries: [], rules: {} };

function resetSpecs() {
  specState = { entries: [], rules: {} };
  $("#spec-box").classList.add("hidden");
  $("#spec-fields").innerHTML = "";
  $("#custom-product").value = "";
  $("#brand-model").value = "";
}

function allowedOptionsFor(groupIdx) {
  const [groupName, allOpts] = specState.entries[groupIdx];
  let allowed = null;
  for (let p = 0; p < groupIdx; p++) {
    const parentName = specState.entries[p][0];
    const parentRules = specState.rules[parentName];
    if (!parentRules) continue;
    const parentEl = document.querySelector(`.spec-group[data-idx="${p}"]`);
    if (!parentEl || parentEl.classList.contains("hidden")) continue;
    const checkedVals = [...parentEl.querySelectorAll("input[type=checkbox]:checked")].map((cb) => cb.value);
    if (!checkedVals.length) continue;
    let union = new Set();
    let hasSpecificRule = false;
    for (const val of checkedVals) {
      const rule = parentRules[val]?.[groupName];
      if (Array.isArray(rule) && rule.length) {
        hasSpecificRule = true;
        rule.forEach((o) => union.add(o));
      } else {
        allOpts.forEach((o) => union.add(o));
      }
    }
    if (hasSpecificRule) {
      allowed = allowed ? new Set([...allowed].filter((o) => union.has(o))) : union;
    }
  }
  return allowed;
}

function updateCascadingSpecs() {
  const total = specState.entries.length;
  for (let i = 0; i < total; i++) {
    const el = document.querySelector(`.spec-group[data-idx="${i}"]`);
    if (!el) continue;
    let visible = i === 0;
    if (i > 0) {
      const prevEl = document.querySelector(`.spec-group[data-idx="${i - 1}"]`);
      const prevChecked = prevEl && !prevEl.classList.contains("hidden") &&
        prevEl.querySelectorAll("input[type=checkbox]:checked").length > 0;
      visible = Boolean(prevChecked);
    }
    el.classList.toggle("hidden", !visible);
    if (!visible) {
      el.querySelectorAll("input[type=checkbox]").forEach((cb) => { cb.checked = false; });
      continue;
    }
    if (i > 0) {
      const allowed = allowedOptionsFor(i);
      el.querySelectorAll(".spec-chip").forEach((chip) => {
        const cb = chip.querySelector("input[type=checkbox]");
        const show = !allowed || allowed.has(cb.value);
        chip.classList.toggle("hidden", !show);
        if (!show) cb.checked = false;
      });
    }
  }
}

let specLoadId = 0;
async function loadSpecs(cat, sub) {
  const my = ++specLoadId;
  if (!cat || !sub) { resetSpecs(); return; }
  $("#spec-fields").innerHTML = `<p class="muted">Loading product options…</p>`;
  $("#spec-box").classList.remove("hidden");
  try {
    const d = await api(`/api/specs?category=${encodeURIComponent(cat)}&subcategory=${encodeURIComponent(sub)}`);
    if (my !== specLoadId) return;
    const entries = Object.entries(d.specs || {});
    specState = { entries, rules: d.rules || {} };
    if (!entries.length) { $("#spec-fields").innerHTML = ""; return; }
    const total = entries.length;
    $("#spec-fields").innerHTML = entries.map(([label, opts], i) => `
      <div class="spec-group${i > 0 ? " hidden" : ""}" data-idx="${i}">
        <div class="spec-group-title">
          <span class="spec-step-num">Step ${i + 1} of ${total}</span> ${esc(label)}
          ${i < total - 1 ? `<small class="muted">(select at least one to show next options)</small>` : ""}
        </div>
        <div class="spec-options">
          ${opts.map((opt) => `
            <label class="spec-chip">
              <input type="checkbox" value="${esc(opt)}">
              <span>${esc(opt)}</span>
            </label>`).join("")}
        </div>
      </div>`).join("");
    $("#spec-fields").onchange = (e) => {
      if (e.target && e.target.matches("input[type=checkbox]")) updateCascadingSpecs();
    };
    updateCascadingSpecs();
  } catch (e) {
    if (my !== specLoadId) return;
    $("#spec-fields").innerHTML = `<p class="muted">Could not load specification options.</p>`;
  }
}

$("#category-select").onchange = () => {
  fillSubs($("#category-select"), $("#subcategory-select"));
  resetSpecs();
  $("#find-btn").disabled = true;
};
$("#subcategory-select").onchange = () => {
  const cat = $("#category-select").value, sub = $("#subcategory-select").value;
  $("#find-btn").disabled = !sub;
  loadSpecs(cat, sub);
};
$("#clear-specs-btn").onclick = () => {
  document.querySelectorAll("#spec-fields input[type=checkbox]").forEach((cb) => { cb.checked = false; });
  $("#custom-product").value = "";
  $("#brand-model").value = "";
  updateCascadingSpecs();
};
$("#find-btn").onclick = () => {
  const cat = $("#category-select").value, sub = $("#subcategory-select").value, city = $("#city-select").value;
  const checked = [...document.querySelectorAll("#spec-fields .spec-group:not(.hidden) input[type=checkbox]:checked")]
    .map((cb) => cb.value.trim());
  const customProduct = ($("#custom-product").value || "").trim();
  const brand = ($("#brand-model").value || "").trim();
  const parts = [customProduct, brand, ...checked].filter(Boolean);
  const specs = parts.join(" ");
  const sortMode = $("#rank-select")?.value || "rating";
  loadVendors(cat, sub, city, parts, specs, sortMode);
};

// ---------- step 2: unified online + offline vendors with Price-wise / Rating & Review-wise toggle & 5 -> 20 -> 50 pagination ----------
let vendorSearch = 0;  // ignore answers to an older search
let unifiedState = { data: null, sortMode: "rating", visibleCount: 5 };

const PROVIDER_LABELS = {
  gemini_google_search: "Google Search (Gemini)",
  serper: "Google Shopping (Serper)",
  serpapi: "Google Shopping (SerpApi)",
  demo: "DEMO",
};

function sourceBar(sources) {
  const label = { connected: "connected", not_configured: "not connected", link_only: "link only", error: "error" };
  return sources
    .filter((s) => s.id === "google" || s.id === "web_search")
    .map((s) => `
      <span class="src src-${esc(s.status)}" title="${esc(s.detail || s.provides)}">
        <strong>${esc(s.name)}</strong> · ${esc(label[s.status] || s.status)}
      </span>`).join("");
}

function setSortMode(mode) {
  unifiedState.sortMode = mode === "price" ? "price" : "rating";
  unifiedState.visibleCount = 5;
  document.querySelectorAll("#sort-tabs .sort-tab").forEach((btn) => {
    btn.classList.toggle("active", btn.dataset.sort === unifiedState.sortMode);
  });
  if ($("#rank-select")) $("#rank-select").value = unifiedState.sortMode;
  renderUnifiedResults();
}

document.querySelectorAll("#sort-tabs .sort-tab").forEach((btn) => {
  btn.onclick = () => setSortMode(btn.dataset.sort);
});

$("#load-more-btn").onclick = () => {
  if (unifiedState.visibleCount < 20) {
    unifiedState.visibleCount = 20;
  } else {
    unifiedState.visibleCount = 50;
  }
  renderUnifiedResults();
};

async function loadVendors(cat, sub, city, specParts = [], specs = "", sortMode = "rating") {
  const my = ++vendorSearch;
  unifiedState = { data: null, sortMode: sortMode === "price" ? "price" : "rating", visibleCount: 5 };
  document.querySelectorAll("#sort-tabs .sort-tab").forEach((btn) => {
    btn.classList.toggle("active", btn.dataset.sort === unifiedState.sortMode);
  });

  const q = `category=${encodeURIComponent(cat)}&subcategory=${encodeURIComponent(sub)}`
    + (city ? `&city=${encodeURIComponent(city)}` : "")
    + (specs ? `&specs=${encodeURIComponent(specs)}` : "");
  $("#chosen-sub").textContent = specParts.length ? `${sub} (${specParts.join(", ")})` : sub;
  $("#stores-where").textContent = city ? `in ${city}` : "in India";
  $("#result-summary").textContent = "";
  $("#unified-notes").innerHTML = "";
  $("#unified-results").innerHTML = `<p class="muted">Searching Google Maps &amp; online vendors…</p>`;
  $("#load-more-btn").classList.add("hidden");
  go(2);

  api("/api/sources").then((d) => {
    if (my === vendorSearch) $("#source-bar").innerHTML = sourceBar(d.sources || []);
  }).catch(() => {});

  api(`/api/vendors/top?${q}`).then((d) => {
    if (my !== vendorSearch) return;
    unifiedState.data = d;
    renderUnifiedResults();
  }).catch((e) => {
    if (my !== vendorSearch) return;
    $("#unified-results").innerHTML = `<p class="error">${esc(e.message)}</p>`;
  });
}

function renderReviewBlock(item) {
  const hasScore = item.score != null && Number(item.score) > 0;
  const scoreBadge = hasScore
    ? `<span class="rev-score">Tie-breaker score: ${Number(item.score).toFixed(2)}/5</span>`
    : `<span class="rev-score muted">Tie-breaker score: —</span>`;
  const summary = item.review_summary ? `<div class="rev-summary">${scoreBadge} ${esc(item.review_summary)}</div>` : `<div class="rev-summary">${scoreBadge}</div>`;
  const pros = (item.review_pros || []).map((p) => `<span class="rev-tag pro">+ ${esc(p)}</span>`).join("");
  const cons = (item.review_cons || []).map((c) => `<span class="rev-tag con">⚠ ${esc(c)}</span>`).join("");
  const tags = (pros || cons) ? `<div class="rev-tags">${pros}${cons}</div>` : "";
  const revs = item.reviews || [];
  const details = revs.length ? `
    <details class="reviews">
      <summary>Read &amp; compare ${revs.length} review${revs.length > 1 ? "s" : ""}</summary>
      <ul class="review-list">
        ${revs.map((rv) => `
          <li>
            ${rv.rating != null ? `<span class="stars">${stars(rv.rating)}</span>` : ""}
            <strong>${esc(rv.author || "Customer")}</strong>
            ${rv.source ? `<small class="muted">· ${esc(rv.source)}</small>` : ""}
            ${rv.date ? `<small class="muted">· ${esc(rv.date)}</small>` : ""}
            <br><small>${esc(rv.text)}</small>
          </li>`).join("")}
      </ul>
    </details>` : "";
  return summary + tags + details;
}

function renderUnifiedItem(item, idx, mode) {
  const img = safeUrl(item.image);
  const isOffline = item.vendor_type === "offline";
  const badge = isOffline
    ? `<span class="vendor-type offline">Offline Store</span>`
    : `<span class="vendor-type online">Online</span>`;

  const priceTag = !isOffline && item.price_source === "live_page"
    ? ` <small class="muted" title="Price verified directly on the vendor webpage">✓ live</small>`
    : (!isOffline && item.price_source === "google_shopping"
      ? ` <small class="muted" title="Vendor page blocked automated check; showing Google Shopping price">(shopping)</small>`
      : (!isOffline && item.price_source === "search_snippet"
        ? ` <small class="muted" title="Vendor page blocked automated check; showing search snippet price">(snippet)</small>`
        : ""));

  const priceHtml = item.price_inr != null
    ? `<span class="price ${mode === "price" && idx === 0 ? "best" : ""}">${inr(item.price_inr)}</span>${priceTag}`
    : "";

  const ratingTag = !isOffline && item.rating_source === "live_page"
    ? ` <small class="muted" title="Rating verified directly on the vendor webpage">✓ live</small>`
    : (!isOffline && item.rating_source === "google_shopping"
      ? ` <small class="muted" title="Vendor page blocked automated check; showing Google Shopping rating">· Google Shopping</small>`
      : (!isOffline && item.rating_source === "search_snippet"
        ? ` <small class="muted" title="Vendor page blocked automated check; showing search snippet rating">· snippet</small>`
        : ""));

  const ratingHtml = item.rating != null
    ? `<span class="stars">${stars(item.rating)}</span><strong>${item.rating}</strong>
       ${item.rating_count != null ? `<small class="muted">(${Number(item.rating_count).toLocaleString("en-IN")} ${item.demo ? "ratings, DEMO" : "ratings"})</small>` : ""}${ratingTag}`
    : `<small class="muted">No rating shown</small>`;

  const isGoogleUrl = (u) => /^https:\/\/([^/]*\.)?google\./i.test(u || "");
  const rawUrl = safeUrl(item.url);
  const detailsUrl = isOffline
    ? (safeUrl(item.website) || safeUrl(item.maps_url))
    : (rawUrl && !isGoogleUrl(rawUrl) ? rawUrl : null);

  return `
    <li><div class="vendor-row">
      ${img ? `<img class="vendor-thumb" src="${img}" alt="${esc(item.product || item.seller)}" loading="lazy" onerror="this.style.display='none'">` : ""}
      <div class="vendor-info">
        <div class="vendor-head-line">
          ${badge}
          <strong>${esc(item.seller)}</strong>
          ${priceHtml}
        </div>
        <div class="vendor-rating-line">${ratingHtml}</div>
        ${isOffline
          ? `${item.address ? `<small>${esc(item.address)}</small>` : ""}${item.phone ? `<br><small>📞 ${esc(item.phone)}</small>` : ""}`
          : `<small>${esc(item.product)}</small>${item.note ? `<br><small class="muted">${esc(item.note)}</small>` : ""}`
        }
        ${renderReviewBlock(item)}
        ${detailsUrl ? `<div class="vendor-actions"><a class="details-link" href="${detailsUrl}" target="_blank" rel="noopener noreferrer">Show details ↗</a></div>` : ""}
      </div>
    </div></li>`;
}

function renderUnifiedResults() {
  const d = unifiedState.data;
  if (!d) return;

  const notes = [];
  if (d.stores_note) notes.push(`<p class="${d.stores_status === "error" ? "error" : "warn"}">${esc(d.stores_note)}</p>`);
  if (d.online_note) notes.push(`<p class="${d.online_status === "unavailable" ? "warn" : "warn"}">${esc(d.online_note)}</p>`);
  $("#unified-notes").innerHTML = notes.join("");

  const fullList = unifiedState.sortMode === "price"
    ? (d.items_by_price || [])
    : (d.items_by_rating || []);

  if (!fullList.length) {
    $("#result-summary").textContent = "0 results";
    $("#unified-results").innerHTML = `<p class="muted">No matching online or offline vendors found.</p>`;
    $("#load-more-btn").classList.add("hidden");
    return;
  }

  const limit = Math.min(unifiedState.visibleCount, fullList.length, 50);
  const slice = fullList.slice(0, limit);
  const prov = PROVIDER_LABELS[d.online_provider] || d.online_provider || "Web Search";
  const onlineCount = slice.filter((x) => x.vendor_type === "online").length;
  const offlineCount = slice.filter((x) => x.vendor_type === "offline").length;

  $("#result-summary").textContent = `Showing ${slice.length} of ${fullList.length} (${onlineCount} online, ${offlineCount} offline)`;
  $("#unified-results").innerHTML = `
    <ol class="vendor-list unified-list">
      ${slice.map((item, i) => renderUnifiedItem(item, i, unifiedState.sortMode)).join("")}
    </ol>
    <p class="muted small" style="margin:10px 0 0">Online source: ${esc(prov)}${d.online_searched ? ` · ${d.online_searched} shopping results` : ""}.</p>
  `;

  const moreBtn = $("#load-more-btn");
  if (limit < fullList.length && limit < 50) {
    const nextTarget = limit < 20 ? Math.min(20, fullList.length) : Math.min(50, fullList.length);
    const nextAdd = nextTarget - limit;
    moreBtn.textContent = `More (+${nextAdd} → show ${nextTarget})`;
    moreBtn.classList.remove("hidden");
  } else {
    moreBtn.classList.add("hidden");
  }
}

loadCategories().catch((e) => { $("#category-select").innerHTML = `<option>${esc(e.message)}</option>`; });
