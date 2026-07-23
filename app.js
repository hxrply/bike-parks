/* Bike Park Finder — client-side only.
   Data: data.json (hand-seeded, coordinates pre-geocoded — see README).
   Search geocoding: postcodes.io for UK postcodes (fast + precise), falling
   back to Nominatim/OpenStreetMap for anything else (cities, non-UK postcodes,
   addresses worldwide). Map tiles: OpenStreetMap via Leaflet.

   Note for later: Nominatim's public endpoint is rate-limited (~1 req/sec)
   and meant for light use — fine here since it's only called once per search,
   but a self-hosted/paid geocoder would be worth it at real traffic. */

const POSTCODES_LOOKUP_URL = "https://api.postcodes.io/postcodes/";
const OUTCODE_LOOKUP_URL = "https://api.postcodes.io/outcodes/";
const NOMINATIM_URL = "https://nominatim.openstreetmap.org/search";

const els = {
  form: document.getElementById("searchForm"),
  postcodeInput: document.getElementById("postcodeInput"),
  radiusSelect: document.getElementById("radiusSelect"),
  searchBtn: document.getElementById("searchBtn"),
  heroStatus: document.getElementById("heroStatus"),
  resultsList: document.getElementById("resultsList"),
  loadingMsg: document.getElementById("loadingMsg"),
  filterChips: document.getElementById("filterChips"),
};

let map;
let parks = [];          // full dataset, each carries lat/lng from data.json plus .marker/.cardEl once rendered
let userMarker = null;
let userLocation = null; // {lat, lng, label}
let activeFilter = "all";

init();

async function init() {
  map = L.map("map", { scrollWheelZoom: true }).setView([20, 10], 2); // whole-world view
  L.tileLayer("https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png", {
    maxZoom: 18,
    attribution: "&copy; OpenStreetMap contributors",
  }).addTo(map);

  els.form.addEventListener("submit", onSearchSubmit);
  els.filterChips.addEventListener("click", onFilterClick);

  try {
    const res = await fetch("data.json");
    const raw = await res.json();
    parks = raw.map((p) => ({ ...p, distanceMiles: null }));
  } catch (err) {
    console.error(err);
    els.loadingMsg.textContent = "Couldn't load the bike park directory. Try refreshing.";
    return;
  }

  parks.forEach(addMarkerForPark);
  renderList();
  fitMapToVisibleParks();
}

/* ---------- geocoding the user's search ---------- */

async function geocodeQuery(rawInput) {
  const cleaned = rawInput.trim();
  if (!cleaned) return null;
  const upper = cleaned.toUpperCase();

  // 1) try as a full UK postcode
  try {
    const res = await fetch(POSTCODES_LOOKUP_URL + encodeURIComponent(upper));
    if (res.ok) {
      const body = await res.json();
      if (body.result) {
        return { lat: body.result.latitude, lng: body.result.longitude, label: body.result.postcode };
      }
    }
  } catch (e) { /* fall through */ }

  // 2) try as a UK outcode (postcode district), e.g. "CM3"
  const outcodeCandidate = upper.split(" ")[0];
  try {
    const res = await fetch(OUTCODE_LOOKUP_URL + encodeURIComponent(outcodeCandidate));
    if (res.ok) {
      const body = await res.json();
      if (body.result) {
        return { lat: body.result.latitude, lng: body.result.longitude, label: body.result.outcode };
      }
    }
  } catch (e) { /* fall through */ }

  // 3) fall back to worldwide search (cities, addresses, non-UK postcodes)
  try {
    const url = `${NOMINATIM_URL}?format=json&limit=1&q=${encodeURIComponent(cleaned)}`;
    const res = await fetch(url, { headers: { Accept: "application/json" } });
    if (res.ok) {
      const body = await res.json();
      if (body && body[0]) {
        return { lat: Number(body[0].lat), lng: Number(body[0].lon), label: shortenPlaceName(body[0].display_name) };
      }
    }
  } catch (e) { /* fall through */ }

  return null;
}

function shortenPlaceName(displayName) {
  return displayName.split(",").slice(0, 3).join(",").trim();
}

/* ---------- search ---------- */

async function onSearchSubmit(evt) {
  evt.preventDefault();
  const query = els.postcodeInput.value;
  els.searchBtn.disabled = true;
  els.searchBtn.textContent = "Searching…";
  els.heroStatus.textContent = "Looking up that location…";

  const geo = await geocodeQuery(query);

  els.searchBtn.disabled = false;
  els.searchBtn.textContent = "Search";

  if (!geo) {
    els.heroStatus.textContent = `Couldn't find "${query}" — try a postcode, town, or "city, country".`;
    return;
  }

  userLocation = geo;
  placeUserMarker(geo);

  const radius = Number(els.radiusSelect.value);
  parks.forEach((p) => {
    p.distanceMiles = haversineMiles(geo.lat, geo.lng, p.lat, p.lng);
  });

  const withinRadius = parks.filter((p) => p.distanceMiles <= radius).length;
  els.heroStatus.textContent = `Showing bike parks within ${radius >= 99999 ? "the world" : radius + " miles"} of ${geo.label}. Found ${withinRadius}.`;

  renderList();
  fitMapToVisibleParks();
}

function placeUserMarker(geo) {
  if (userMarker) map.removeLayer(userMarker);
  userMarker = L.marker([geo.lat, geo.lng], {
    icon: L.divIcon({ className: "", html: '<div class="bp-pin bp-pin-you"></div>', iconSize: [18, 18] }),
    zIndexOffset: 1000,
  })
    .addTo(map)
    .bindPopup(`<strong>You</strong><br>${geo.label}`);
}

/* ---------- filtering / visibility ---------- */

function onFilterClick(evt) {
  const btn = evt.target.closest(".chip");
  if (!btn) return;
  activeFilter = btn.dataset.filter;
  [...els.filterChips.querySelectorAll(".chip")].forEach((c) =>
    c.classList.toggle("chip-active", c === btn)
  );
  renderList();
  fitMapToVisibleParks();
}

function visibleParks() {
  let list = parks.filter((p) => activeFilter === "all" || p.type === activeFilter);
  if (userLocation) {
    const radius = Number(els.radiusSelect.value);
    list = list.filter((p) => p.distanceMiles === null || p.distanceMiles <= radius);
    list.sort((a, b) => a.distanceMiles - b.distanceMiles);
  } else {
    list.sort((a, b) => a.name.localeCompare(b.name));
  }
  return list;
}

/* ---------- rendering ---------- */

function renderList() {
  const list = visibleParks();
  els.resultsList.innerHTML = "";

  if (list.length === 0) {
    const msg = document.createElement("p");
    msg.className = "empty-msg";
    msg.textContent = "No bike parks match this filter/radius. Try a wider radius or a different filter.";
    els.resultsList.appendChild(msg);
  }

  list.forEach((park) => {
    const card = buildCard(park);
    park.cardEl = card;
    els.resultsList.appendChild(card);
  });

  // hide/show markers to match filtered set
  const visibleIds = new Set(list.map((p) => p.id));
  parks.forEach((p) => {
    if (!p.marker) return;
    const shouldShow = visibleIds.has(p.id);
    const has = map.hasLayer(p.marker);
    if (shouldShow && !has) p.marker.addTo(map);
    if (!shouldShow && has) map.removeLayer(p.marker);
  });
}

function buildCard(park) {
  const card = document.createElement("div");
  card.className = "park-card";
  card.dataset.id = park.id;

  const distanceHtml =
    park.distanceMiles != null ? `<span class="distance-badge">${formatDistance(park.distanceMiles)}</span>` : "";

  const statusHtml = park.status ? `<div class="status-note">${escapeHtml(park.status)}</div>` : "";

  const tagsHtml = (park.tags || [])
    .map((t) => `<span class="tag">${escapeHtml(t)}</span>`)
    .join("");

  const mapsHref = `https://www.google.com/maps/dir/?api=1&destination=${park.lat},${park.lng}`;
  const locationLine = `${park.address} &middot; ${park.country}`;

  const actionsHtml =
    park.type === "paid"
      ? `<a class="primary" href="${park.website}" target="_blank" rel="noopener">Visit &amp; book &rarr;</a>
         <a href="${mapsHref}" target="_blank" rel="noopener">Directions</a>`
      : `<a class="primary" href="${mapsHref}" target="_blank" rel="noopener">Directions &rarr;</a>
         <a href="${park.website}" target="_blank" rel="noopener">More info</a>`;

  const thumbHtml = park.image
    ? `<img class="park-thumb" src="${park.image}" alt="${escapeHtml(park.name)}" loading="lazy">`
    : `<div class="park-thumb park-thumb-placeholder">${park.type === "paid" ? "£" : "🌲"}</div>`;

  card.innerHTML = `
    <div class="park-card-top">
      ${thumbHtml}
      <div class="park-card-info">
        <p class="park-name">${escapeHtml(park.name)}</p>
        <p class="park-address">${escapeHtml(park.address)} &middot; ${escapeHtml(park.country)}</p>
      </div>
      ${distanceHtml}
    </div>
    <span class="badge ${park.type === "paid" ? "badge-paid" : "badge-free"}">${
      park.type === "paid" ? "Paid" : "Free"
    }</span>
    ${statusHtml}
    <p class="park-desc">${escapeHtml(park.description)}</p>
    <div class="tag-row">${tagsHtml}</div>
    <div class="card-actions">${actionsHtml}</div>
  `;

  card.addEventListener("click", () => focusPark(park));
  return card;
}

function addMarkerForPark(park) {
  const marker = L.marker([park.lat, park.lng], {
    icon: L.divIcon({
      className: "",
      html: `<div class="bp-pin ${park.type === "paid" ? "bp-pin-paid" : "bp-pin-free"}">${
        park.type === "paid" ? "£" : "🌲"
      }</div>`,
      iconSize: [26, 26],
    }),
  }).addTo(map);

  const photoHtml = park.image
    ? `<img class="popup-photo" src="${park.image}" alt="${escapeHtml(park.name)}">
       ${park.imageCredit ? `<div class="popup-photo-credit">Photo: ${escapeHtml(park.imageCredit)} (Wikimedia Commons)</div>` : ""}`
    : "";

  marker.bindPopup(
    `${photoHtml}<strong>${escapeHtml(park.name)}</strong><br>${escapeHtml(park.address)}, ${escapeHtml(park.country)}<br><a href="${park.website}" target="_blank" rel="noopener">${park.website.replace(/^https?:\/\//, "")}</a>`,
    { maxWidth: 280 }
  );
  marker.on("click", () => focusPark(park, { panMap: false }));
  park.marker = marker;
}

function focusPark(park, opts = {}) {
  const { panMap = true } = opts;
  [...els.resultsList.querySelectorAll(".park-card")].forEach((c) =>
    c.classList.toggle("active", c === park.cardEl)
  );
  if (park.cardEl) park.cardEl.scrollIntoView({ behavior: "smooth", block: "nearest" });
  if (panMap && park.marker) {
    map.setView(park.marker.getLatLng(), Math.max(map.getZoom(), 11), { animate: true });
  }
  if (park.marker) park.marker.openPopup();
}

function fitMapToVisibleParks() {
  const list = visibleParks();
  const points = list.map((p) => [p.lat, p.lng]);
  if (userLocation) points.push([userLocation.lat, userLocation.lng]);
  if (points.length === 0) return;
  if (points.length === 1) {
    map.setView(points[0], 11);
    return;
  }
  map.fitBounds(points, { padding: [40, 40], maxZoom: 12 });
}

/* ---------- utils ---------- */

function haversineMiles(lat1, lon1, lat2, lon2) {
  const R = 3958.8; // miles
  const toRad = (d) => (d * Math.PI) / 180;
  const dLat = toRad(lat2 - lat1);
  const dLon = toRad(lon2 - lon1);
  const a =
    Math.sin(dLat / 2) ** 2 +
    Math.cos(toRad(lat1)) * Math.cos(toRad(lat2)) * Math.sin(dLon / 2) ** 2;
  return R * (2 * Math.atan2(Math.sqrt(a), Math.sqrt(1 - a)));
}

function formatDistance(miles) {
  if (miles < 1000) return `${miles.toFixed(1)} mi`;
  return `${Math.round(miles)} mi`;
}

function escapeHtml(str) {
  const div = document.createElement("div");
  div.textContent = str ?? "";
  return div.innerHTML;
}
