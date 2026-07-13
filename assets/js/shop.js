/* ============================================================
   SHOP — renders products from window.BBG_DATA.products (CMS-driven)
   ============================================================ */
(function () {
  "use strict";

  // Official Broadway Boxing palette + LA colorways
  const C = {
    ink: "#111110", ink2: "#0c0c0b", bone: "#f2efe6", grey: "#a6a6a6",
    red: "#8b1e1e", green: "#1e3d2f",
    dodger: "#1e5bb8", lakerpurple: "#4b2e83", gold: "#f2a900",
  };
  const col = (v) => (C[v] ? C[v] : v || C.ink); // resolve palette name or raw hex
  const mark = (x, y, s, c) =>
    `<g transform="translate(${x},${y})" fill="${c}" font-family="'Bebas Neue', Impact, sans-serif" text-anchor="middle"><text font-size="${s}" letter-spacing="-1">BB</text></g>`;

  const SHAPES = {
    tee: (b, a) => `<svg class="merch-svg" viewBox="0 0 300 300"><rect width="300" height="300" fill="${C.ink2}"/><path d="M110 70 L80 82 L64 120 L86 132 L96 116 L96 236 Q96 244 104 244 L196 244 Q204 244 204 236 L204 116 L214 132 L236 120 L220 82 L190 70 Q150 96 110 70 Z" fill="${b}"/><path d="M110 70 Q150 96 190 70 L178 76 Q150 100 122 76 Z" fill="${a}" opacity=".85"/>${mark(150,175,30,a)}</svg>`,
    hoodie: (b, a) => `<svg class="merch-svg" viewBox="0 0 300 300"><rect width="300" height="300" fill="${C.ink2}"/><path d="M104 74 L74 88 L56 128 L80 140 L92 122 L92 240 Q92 248 100 248 L200 248 Q208 248 208 240 L208 122 L220 140 L244 128 L226 88 L196 74 Q150 92 104 74Z" fill="${b}"/><path d="M120 74 Q150 104 180 74 Q182 108 150 116 Q118 108 120 74Z" fill="${a}" opacity=".9"/><rect x="118" y="150" width="64" height="40" rx="6" fill="${C.ink2}" opacity=".35"/><line x1="132" y1="96" x2="128" y2="150" stroke="${a}" stroke-width="3" stroke-linecap="round"/><line x1="168" y1="96" x2="172" y2="150" stroke="${a}" stroke-width="3" stroke-linecap="round"/>${mark(150,138,22,a)}</svg>`,
    jacket: (b, a) => `<svg class="merch-svg" viewBox="0 0 300 300"><rect width="300" height="300" fill="${C.ink2}"/><path d="M100 72 L72 86 L58 126 L82 138 L94 120 L94 244 L150 244 L150 84 Q120 92 100 72Z" fill="${b}"/><path d="M200 72 L228 86 L242 126 L218 138 L206 120 L206 244 L150 244 L150 84 Q180 92 200 72Z" fill="${b}" opacity=".92"/><rect x="146" y="84" width="8" height="160" fill="${a}"/><rect x="94" y="118" width="112" height="8" fill="${a}" opacity=".7"/><rect x="94" y="132" width="112" height="4" fill="${C.bone}" opacity=".5"/>${mark(122,150,18,a)}</svg>`,
    cap: (b, a) => `<svg class="merch-svg" viewBox="0 0 300 300"><rect width="300" height="300" fill="${C.ink2}"/><path d="M70 168 Q70 96 150 96 Q230 96 230 168 L150 168 Z" fill="${b}"/><path d="M70 168 L246 168 Q250 186 230 190 L74 190 Q66 184 70 168Z" fill="${a}"/>${mark(150,148,26,a)}</svg>`,
    beanie: (b, a) => `<svg class="merch-svg" viewBox="0 0 300 300"><rect width="300" height="300" fill="${C.ink2}"/><path d="M92 190 Q92 100 150 100 Q208 100 208 190 Z" fill="${b}"/><rect x="84" y="188" width="132" height="26" rx="8" fill="${a}"/>${mark(150,158,26,a)}</svg>`,
    wraps: (b, a) => `<svg class="merch-svg" viewBox="0 0 300 300"><rect width="300" height="300" fill="${C.ink2}"/><g transform="rotate(-12 150 150)"><ellipse cx="150" cy="150" rx="66" ry="70" fill="none" stroke="${b}" stroke-width="20"/><ellipse cx="150" cy="150" rx="66" ry="70" fill="none" stroke="${a}" stroke-width="20" stroke-dasharray="26 200" stroke-dashoffset="10"/><rect x="140" y="70" width="20" height="26" fill="${a}"/></g>${mark(150,158,22,C.bone)}</svg>`,
    gloves: (b, a) => { const g = (dx, fl) => `<g transform="translate(${dx},0) scale(${fl},1) translate(${fl<0?-300:0},0)"><path d="M96 130 Q96 96 132 96 Q170 96 176 128 L178 168 Q178 208 138 208 Q100 208 98 172 Z" fill="${b}"/><path d="M96 150 Q84 150 84 166 Q84 184 100 184 L104 150 Z" fill="${b}"/><rect x="110" y="196" width="60" height="20" rx="6" fill="${a}"/></g>`; return `<svg class="merch-svg" viewBox="0 0 300 300"><rect width="300" height="300" fill="${C.ink2}"/>${g(-46,1)}${g(46,-1)}${mark(150,262,18,a)}</svg>`; },
    shorts: (b, a) => `<svg class="merch-svg" viewBox="0 0 300 300"><rect width="300" height="300" fill="${C.ink2}"/><path d="M96 100 L204 100 L204 150 L166 210 L150 160 L134 210 L96 150 Z" fill="${b}"/><rect x="96" y="100" width="108" height="16" fill="${a}"/>${mark(126,150,18,a)}</svg>`,
    bag: (b, a) => `<svg class="merch-svg" viewBox="0 0 300 300"><rect width="300" height="300" fill="${C.ink2}"/><rect x="66" y="130" width="168" height="86" rx="26" fill="${b}"/><path d="M116 132 Q116 108 150 108 Q184 108 184 132" fill="none" stroke="${a}" stroke-width="9"/><rect x="66" y="160" width="168" height="20" fill="${a}" opacity=".85"/>${mark(150,176,22,C.ink2)}</svg>`,
    giftcard: () => `<svg class="merch-svg" viewBox="0 0 300 300"><rect width="300" height="300" fill="${C.ink2}"/><rect x="60" y="96" width="180" height="112" rx="12" fill="${C.ink}"/><rect x="60" y="96" width="180" height="112" rx="12" fill="none" stroke="${C.gold}" stroke-width="2"/><rect x="76" y="118" width="34" height="26" rx="4" fill="${C.gold}"/>${mark(150,180,30,C.bone)}<text x="150" y="200" fill="${C.gold}" font-family="Oswald,sans-serif" font-size="12" letter-spacing="3" text-anchor="middle">GIFT CARD</text></svg>`,
  };

  // Tee with a printed slogan across the chest
  function teeText(body, accent, slogan) {
    const words = String(slogan).toUpperCase().split(/\s+/);
    const lines = []; let cur = "";
    words.forEach((w) => {
      if ((cur + " " + w).trim().length <= 12) cur = (cur + " " + w).trim();
      else { if (cur) lines.push(cur); cur = w; }
    });
    if (cur) lines.push(cur);
    const L = lines.slice(0, 4);
    const fs = L.length >= 4 ? 13 : L.length === 3 ? 15 : 18;
    const startY = 172 - (L.length - 1) * fs * 0.58;
    const texts = L.map((l, i) =>
      `<text x="150" y="${Math.round(startY + i * fs * 1.12)}" font-family="'Bebas Neue', Impact, sans-serif" font-size="${fs}" letter-spacing="0.5" fill="${accent}" text-anchor="middle">${l}</text>`
    ).join("");
    return `<svg class="merch-svg" viewBox="0 0 300 300"><rect width="300" height="300" fill="${C.ink2}"/>` +
      `<path d="M110 70 L80 82 L64 120 L86 132 L96 116 L96 236 Q96 244 104 244 L196 244 Q204 244 204 236 L204 116 L214 132 L236 120 L220 82 L190 70 Q150 96 110 70 Z" fill="${body}"/>` +
      `<path d="M110 70 Q150 96 190 70 L178 76 Q150 100 122 76 Z" fill="${accent}" opacity=".45"/>${texts}</svg>`;
  }

  function visual(p) {
    if (p.photo) return `<img src="${p.photo}" alt="${p.name}" loading="lazy" style="width:100%;height:100%;object-fit:cover">`;
    if (p.shape === "tee" && p.slogan) return teeText(col(p.body), col(p.accent), p.slogan);
    const fn = SHAPES[p.shape] || SHAPES.tee;
    return fn(col(p.body), col(p.accent));
  }

  const DATA = (window.BBG_DATA && window.BBG_DATA.products) || [];
  const PRODUCTS = DATA.map((p) => ({ ...p, svg: visual(p) }));
  window.BBG_PRODUCTS = PRODUCTS;

  const priceLabel = (p) => "$" + Number(p.price).toFixed(0);

  function card(p) {
    const sizes = p.sizes || [];
    const sizeSel = sizes.length > 1
      ? `<select class="psize" aria-label="Size" style="background:var(--ink);border:1px solid var(--ink-line);border-radius:4px;color:var(--bone);padding:.5em .6em;font-family:var(--f-body);font-size:.85rem;margin-bottom:12px;width:100%">${sizes.map((s) => `<option>${s}</option>`).join("")}</select>`
      : "";
    return `<article class="product" data-cat="${p.cat}">
      <div class="pimg">${p.badge ? `<span class="badge">${p.badge}</span>` : ""}${p.svg}</div>
      <div class="pbody">
        <span class="pcat">${p.cat}</span>
        <h3>${p.name}</h3>
        <div class="price">${priceLabel(p)}</div>
        ${sizeSel}
        <button class="btn sm block add-btn" data-id="${p.id}">Add To Bag</button>
      </div>
    </article>`;
  }

  const grid = document.getElementById("shopGrid");
  if (grid) {
    const cats = ["All", ...Array.from(new Set(PRODUCTS.map((p) => p.cat)))];
    const fw = document.getElementById("shopFilters");
    fw.innerHTML = cats.map((c, i) => `<button class="chip${i === 0 ? " active" : ""}" data-cat="${c}">${c}</button>`).join("");
    const render = (cat) => { grid.innerHTML = PRODUCTS.filter((p) => cat === "All" || p.cat === cat).map(card).join(""); };
    render("All");
    fw.addEventListener("click", (e) => {
      const chip = e.target.closest(".chip"); if (!chip) return;
      fw.querySelectorAll(".chip").forEach((c) => c.classList.remove("active"));
      chip.classList.add("active"); render(chip.dataset.cat);
    });
  }

  const teaser = document.getElementById("shopTeaser");
  if (teaser) {
    // Badged products first, then the rest — dedup, then take exactly 4 (no empty grid cell)
    const seen = new Set(); const list = [];
    [...PRODUCTS.filter((p) => p.badge), ...PRODUCTS].forEach((p) => {
      if (!seen.has(p.id)) { seen.add(p.id); list.push(p); }
    });
    teaser.innerHTML = list.slice(0, 4).map((p) => `<a href="shop.html" class="product" style="text-decoration:none">
      <div class="pimg">${p.badge ? `<span class="badge">${p.badge}</span>` : ""}${p.svg}</div>
      <div class="pbody"><span class="pcat">${p.cat}</span><h3 style="font-size:1rem">${p.name}</h3><div class="price" style="font-size:1.25rem">${priceLabel(p)}</div></div></a>`).join("");
  }

  document.addEventListener("click", (e) => {
    const btn = e.target.closest(".add-btn"); if (!btn) return;
    const p = PRODUCTS.find((x) => x.id === btn.dataset.id); if (!p) return;
    const sizeEl = btn.closest(".pbody")?.querySelector(".psize");
    const size = sizeEl ? sizeEl.value : (p.sizes && p.sizes.length === 1 ? p.sizes[0] : null);
    window.Cart.add({ id: p.id, name: p.name, price: p.price, size, svg: p.svg });
  });
})();
