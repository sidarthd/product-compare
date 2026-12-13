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
  loadVendors(cat, sub, city, parts, specs);
};

// ---------- step 2: top vendors (Google shops + online vendors price-wise & ratings-wise) ----------
let vendorSearch = 0;  // ignore answers to an older search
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

async function loadVendors(cat, sub, city, specParts = [], specs = "") {
  const my = ++vendorSearch;
  const q = `category=${encodeURIComponent(cat)}&subcategory=${encodeURIComponent(sub)}`
    + (city ? `&city=${encodeURIComponent(city)}` : "")
    + (specs ? `&specs=${encodeURIComponent(specs)}` : "");
  $("#chosen-sub").textContent = specParts.length ? `${sub} (${specParts.join(", ")})` : sub;
  $("#stores-where").textContent = city ? `in ${city}` : "in India";
  $("#stores").innerHTML = `<p class="muted">Searching Google Maps…</p>`;
  $("#prices").innerHTML = `<p class="muted">Searching Google for lowest prices…</p>`;
  $("#online-ratings").innerHTML = `<p class="muted">Searching Google for highest-rated online vendors…</p>`;
  go(2);

  api("/api/sources").then((d) => {
    if (my === vendorSearch) $("#source-bar").innerHTML = sourceBar(d.sources || []);
  }).catch(() => {});

  api(`/api/vendors/top?${q}`).then((d) => {
    if (my !== vendorSearch) return;
    renderStores({ status: d.stores_status, note: d.stores_note, stores: d.stores });
    renderOnlineVendors(d);
  }).catch((e) => {
    if (my !== vendorSearch) return;
    const err = `<p class="error">${esc(e.message)}</p>`;
    $("#stores").innerHTML = err;
    $("#prices").innerHTML = err;
    $("#online-ratings").innerHTML = err;
  });
}

function renderReviewBlock(item) {
  const scoreBadge = item.reviews_analyzed > 0 && item.score ? `<span class="rev-score">Tie-breaker score: ${Number(item.score).toFixed(2)}/5</span>` : "";
  const summary = item.review_summary ? `<div class="rev-summary">${scoreBadge} ${esc(item.review_summary)}</div>` : (scoreBadge ? `<div class="rev-summary">${scoreBadge}</div>` : "");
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

function renderStores(d) {
  const note = d.note ? `<p class="${d.status === "error" ? "error" : "warn"}">${esc(d.note)}</p>` : "";
  if (!d.stores.length) { $("#stores").innerHTML = note + `<p class="muted">No shops found.</p>`; return; }
  $("#stores").innerHTML = note + `<ol class="vendor-list">${d.stores.map((s) => {
    const img = safeUrl(s.image);
    return `
    <li><div class="vendor-row">
      ${img ? `<img class="vendor-thumb" src="${img}" alt="${esc(s.name)}" loading="lazy" onerror="this.style.display='none'">` : ""}
      <div class="vendor-info">
        <strong>${esc(s.name)}</strong>
        ${s.rating != null ? `<span class="stars">${stars(s.rating)}</span>${s.rating}
          <small class="muted">(${Number(s.rating_count).toLocaleString("en-IN")} ${s.demo ? "ratings, DEMO" : "Google ratings"})</small>` : `<small class="muted">no rating yet</small>`}
        ${s.address ? `<br><small>${esc(s.address)}</small>` : ""}
        ${s.phone ? `<br><small>📞 ${esc(s.phone)}</small>` : ""}
        ${renderReviewBlock(s)}
        <small>${[safeUrl(s.maps_url) ? `<a href="${safeUrl(s.maps_url)}" target="_blank" rel="noopener noreferrer">Google Maps ↗</a>` : "",
                     safeUrl(s.website) ? `<a href="${safeUrl(s.website)}" target="_blank" rel="noopener noreferrer">Website ↗</a>` : ""].filter(Boolean).join(" · ")}</small>
      </div>
    </div></li>`;
  }).join("")}</ol>`;
}

function formatOfferList(list, mode) {
  return `<ol class="vendor-list">${list.map((o, i) => {
    const img = safeUrl(o.image);
    return `
    <li><div class="vendor-row">
      ${img ? `<img class="vendor-thumb" src="${img}" alt="${esc(o.product)}" loading="lazy" onerror="this.style.display='none'">` : ""}
      <div class="vendor-info">
        <strong>${esc(o.seller)}</strong>
        <span class="price ${mode === "price" && i === 0 ? "best" : ""}">${inr(o.price_inr)}</span>
        ${o.rating != null ? `<br><span class="stars">${stars(o.rating)}</span><strong>${o.rating}</strong>
          ${o.rating_count != null ? `<small class="muted">(${Number(o.rating_count).toLocaleString("en-IN")} ratings)</small>` : ""}` : `<br><small class="muted">no rating shown</small>`}
        <br><small>${esc(o.product)}</small>
        ${o.note ? `<br><small class="muted">${esc(o.note)}</small>` : ""}
        ${renderReviewBlock(o)}
        <small>${safeUrl(o.url) ? `<a href="${safeUrl(o.url)}" target="_blank" rel="noopener noreferrer">View at ${esc(new URL(o.url).hostname.replace(/^www\./, ""))} ↗</a>` : ""}</small>
      </div>
    </div></li>`;
  }).join("")}</ol>`;
}

function renderOnlineVendors(d) {
  const status = d.online_status;
  if (status !== "ok" && status !== "demo") {
    const msg = `<p class="warn">${esc(d.online_note || "Online vendor search unavailable.")}</p>`;
    $("#prices").innerHTML = msg;
    $("#online-ratings").innerHTML = msg;
    return;
  }
  const note = d.online_note ? `<p class="warn">${esc(d.online_note)}</p>` : "";
  const prov = PROVIDER_LABELS[d.online_provider] || d.online_provider || "Web Search";
  const footer = `<p class="muted small">Source: ${esc(prov)}${d.online_searched ? ` · ${d.online_searched} results` : ""}${d.online_dropped ? ` · ${d.online_dropped} unverified dropped` : ""}.</p>`;
  const byPrice = d.online_by_price || [];
  const byRating = d.online_by_rating || [];
  $("#prices").innerHTML = byPrice.length
    ? note + formatOfferList(byPrice, "price") + footer
    : note + `<p class="muted">No priced offers found.</p>`;
  $("#online-ratings").innerHTML = byRating.length
    ? note + formatOfferList(byRating, "rating") + footer
    : note + `<p class="muted">No rated offers found.</p>`;
}

loadCategories().catch((e) => { $("#category-select").innerHTML = `<option>${esc(e.message)}</option>`; });
