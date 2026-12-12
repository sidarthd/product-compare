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

$("#category-select").onchange = () => { fillSubs($("#category-select"), $("#subcategory-select")); $("#find-btn").disabled = true; };
$("#subcategory-select").onchange = () => { $("#find-btn").disabled = !$("#subcategory-select").value; };
$("#find-btn").onclick = () => {
  const cat = $("#category-select").value, sub = $("#subcategory-select").value, city = $("#city-select").value;
  loadVendors(cat, sub, city);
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

async function loadVendors(cat, sub, city) {
  const my = ++vendorSearch;
  const q = `category=${encodeURIComponent(cat)}&subcategory=${encodeURIComponent(sub)}` + (city ? `&city=${encodeURIComponent(city)}` : "");
  $("#chosen-sub").textContent = sub;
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

function renderStores(d) {
  const note = d.note ? `<p class="${d.status === "error" ? "error" : "warn"}">${esc(d.note)}</p>` : "";
  if (!d.stores.length) { $("#stores").innerHTML = note + `<p class="muted">No shops found.</p>`; return; }
  $("#stores").innerHTML = note + `<ol class="vendor-list">${d.stores.map((s) => `
    <li><strong>${esc(s.name)}</strong>
      ${s.rating != null ? `<span class="stars">${stars(s.rating)}</span>${s.rating}
        <small class="muted">(${Number(s.rating_count).toLocaleString("en-IN")} ${s.demo ? "ratings, DEMO" : "Google ratings"})</small>` : `<small class="muted">no rating yet</small>`}
      ${s.address ? `<br><small>${esc(s.address)}</small>` : ""}
      ${s.phone ? `<br><small>📞 ${esc(s.phone)}</small>` : ""}
      <br><small>${[safeUrl(s.maps_url) ? `<a href="${safeUrl(s.maps_url)}" target="_blank" rel="noopener noreferrer">Google Maps ↗</a>` : "",
                   safeUrl(s.website) ? `<a href="${safeUrl(s.website)}" target="_blank" rel="noopener noreferrer">Website ↗</a>` : ""].filter(Boolean).join(" · ")}</small>
    </li>`).join("")}</ol>`;
}

function formatOfferList(list, mode) {
  return `<ol class="vendor-list">${list.map((o, i) => `
    <li><strong>${esc(o.seller)}</strong>
      <span class="price ${mode === "price" && i === 0 ? "best" : ""}">${inr(o.price_inr)}</span>
      ${o.rating != null ? `<br><span class="stars">${stars(o.rating)}</span><strong>${o.rating}</strong>
        ${o.rating_count != null ? `<small class="muted">(${Number(o.rating_count).toLocaleString("en-IN")} ratings)</small>` : ""}` : `<br><small class="muted">no rating shown</small>`}
      <br><small>${esc(o.product)}</small>
      ${o.note ? `<br><small class="muted">${esc(o.note)}</small>` : ""}
      <br><small>${safeUrl(o.url) ? `<a href="${safeUrl(o.url)}" target="_blank" rel="noopener noreferrer">View at ${esc(new URL(o.url).hostname.replace(/^www\./, ""))} ↗</a>` : ""}</small>
    </li>`).join("")}</ol>`;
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
