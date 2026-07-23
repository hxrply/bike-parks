/* Gear Shop — renders shops.json as categorized cards. Static links only, no cart/checkout. */

async function init() {
  const container = document.getElementById("shopContent");
  try {
    const res = await fetch("shops.json");
    const categories = await res.json();
    container.innerHTML = "";
    categories.forEach((cat) => container.appendChild(buildCategory(cat)));
  } catch (err) {
    console.error(err);
    container.innerHTML = '<p class="empty-msg">Couldn\'t load the shop directory. Try refreshing.</p>';
  }
}

function buildCategory(cat) {
  const section = document.createElement("section");
  section.className = "shop-category";

  const heading = document.createElement("h2");
  heading.className = "section-title";
  heading.textContent = cat.category;
  section.appendChild(heading);

  const grid = document.createElement("div");
  grid.className = "shop-grid";

  cat.shops.forEach((shop) => grid.appendChild(buildShopCard(shop)));

  section.appendChild(grid);
  return section;
}

function buildShopCard(shop) {
  const card = document.createElement("div");
  card.className = "shop-card";
  card.innerHTML = `
    <div class="shop-card-top">
      <p class="shop-name">${escapeHtml(shop.name)}</p>
      <span class="tag">${escapeHtml(shop.region)}</span>
    </div>
    <p class="park-desc">${escapeHtml(shop.description)}</p>
    <div class="card-actions">
      <a class="primary" href="${shop.website}" target="_blank" rel="noopener">Visit site &rarr;</a>
    </div>
  `;
  return card;
}

function escapeHtml(str) {
  const div = document.createElement("div");
  div.textContent = str ?? "";
  return div.innerHTML;
}

init();
