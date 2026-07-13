/* ============================================================
   BROADWAY BOXING GYM — Core app: nav, reveal, cart, toast
   ============================================================ */
(function () {
  "use strict";

  /* ---------- Header scroll state ---------- */
  const hdr = document.querySelector(".hdr");
  const onScroll = () => {
    if (!hdr) return;
    hdr.classList.toggle("solid", window.scrollY > 40);
  };
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  /* ---------- Mobile menu ---------- */
  const burger = document.querySelector(".burger");
  const mnav = document.querySelector(".mobile-nav");
  if (burger && mnav) {
    const toggle = (force) => {
      const open = force ?? !mnav.classList.contains("open");
      mnav.classList.toggle("open", open);
      document.body.classList.toggle("menu-open", open);
      burger.setAttribute("aria-expanded", open);
    };
    burger.addEventListener("click", () => toggle());
    mnav.querySelectorAll("a").forEach((a) => a.addEventListener("click", () => toggle(false)));
  }

  /* ---------- Reveal on scroll ---------- */
  const revEls = document.querySelectorAll("[data-reveal]");
  if ("IntersectionObserver" in window && revEls.length) {
    const io = new IntersectionObserver(
      (entries) => {
        entries.forEach((e) => {
          if (e.isIntersecting) {
            e.target.classList.add("in");
            io.unobserve(e.target);
          }
        });
      },
      { threshold: 0.12, rootMargin: "0px 0px -8% 0px" }
    );
    revEls.forEach((el) => io.observe(el));
  } else {
    revEls.forEach((el) => el.classList.add("in"));
  }

  /* ---------- Count-up stats ---------- */
  const nums = document.querySelectorAll("[data-count]");
  if ("IntersectionObserver" in window && nums.length) {
    const io2 = new IntersectionObserver(
      (entries) => {
        entries.forEach((e) => {
          if (!e.isIntersecting) return;
          const el = e.target;
          const target = parseFloat(el.dataset.count);
          const suffix = el.dataset.suffix || "";
          if (isNaN(target)) { el.textContent = el.dataset.count + suffix; io2.unobserve(el); return; }
          const dur = 1600;
          const start = performance.now();
          const step = (now) => {
            const p = Math.min((now - start) / dur, 1);
            const eased = 1 - Math.pow(1 - p, 3);
            let val = target * eased;
            val = target % 1 === 0 ? Math.floor(val) : val.toFixed(1);
            el.textContent = Number(val).toLocaleString() + suffix;
            if (p < 1) requestAnimationFrame(step);
          };
          requestAnimationFrame(step);
          io2.unobserve(el);
        });
      },
      { threshold: 0.5 }
    );
    nums.forEach((n) => io2.observe(n));
  }

  /* ---------- FAQ accordion ---------- */
  document.querySelectorAll(".faq-item").forEach((item) => {
    const q = item.querySelector(".faq-q");
    const a = item.querySelector(".faq-a");
    if (!q || !a) return;
    q.addEventListener("click", () => {
      const open = item.classList.contains("open");
      item.classList.toggle("open", !open);
      a.style.maxHeight = open ? null : a.scrollHeight + "px";
      q.setAttribute("aria-expanded", !open);
    });
  });

  /* ---------- Toast ---------- */
  let toastEl, toastTimer;
  window.showToast = function (msg) {
    if (!toastEl) {
      toastEl = document.createElement("div");
      toastEl.className = "toast";
      toastEl.innerHTML =
        '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><path d="M20 6L9 17l-5-5"/></svg><span class="tt"></span>';
      document.body.appendChild(toastEl);
    }
    toastEl.querySelector(".tt").textContent = msg;
    toastEl.classList.add("show");
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => toastEl.classList.remove("show"), 2600);
  };

  /* ============================================================
     CART ENGINE  (site-wide, persisted)
     ============================================================ */
  const CART_KEY = "bbg_cart_v1";
  const money = (n) => "$" + n.toFixed(2);

  const readCart = () => {
    try {
      return JSON.parse(localStorage.getItem(CART_KEY)) || [];
    } catch (e) {
      return [];
    }
  };
  const writeCart = (c) => localStorage.setItem(CART_KEY, JSON.stringify(c));

  const Cart = {
    items: readCart(),
    save() {
      writeCart(this.items);
      this.render();
    },
    add(product) {
      const key = product.id + (product.size ? "|" + product.size : "");
      const found = this.items.find((i) => i.key === key);
      if (found) found.qty += 1;
      else
        this.items.push({
          key,
          id: product.id,
          name: product.name,
          price: product.price,
          size: product.size || null,
          svg: product.svg || "",
          qty: 1,
        });
      this.save();
      window.showToast(product.name + " added to bag");
      openDrawer();
    },
    changeQty(key, delta) {
      const it = this.items.find((i) => i.key === key);
      if (!it) return;
      it.qty += delta;
      if (it.qty <= 0) this.items = this.items.filter((i) => i.key !== key);
      this.save();
    },
    remove(key) {
      this.items = this.items.filter((i) => i.key !== key);
      this.save();
    },
    count() {
      return this.items.reduce((s, i) => s + i.qty, 0);
    },
    total() {
      return this.items.reduce((s, i) => s + i.qty * i.price, 0);
    },
    render() {
      // badge
      const c = this.count();
      document.querySelectorAll(".cart-btn .count").forEach((b) => {
        b.textContent = c;
        b.classList.toggle("show", c > 0);
      });
      // drawer body
      const body = document.getElementById("cartBody");
      const totalEl = document.getElementById("cartTotal");
      if (!body) return;
      if (!this.items.length) {
        body.innerHTML =
          '<div class="cart-empty"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M6 2L3 6v14a2 2 0 002 2h14a2 2 0 002-2V6l-3-4z"/><path d="M3 6h18"/><path d="M16 10a4 4 0 01-8 0"/></svg><p>Your bag is empty.</p><a href="shop.html" class="textlink" style="margin-top:14px">Shop the drop <span class="arw">→</span></a></div>';
      } else {
        body.innerHTML = this.items
          .map(
            (i) => `
          <div class="cart-item">
            <div class="ci-img">${i.svg || ""}</div>
            <div>
              <h4>${i.name}</h4>
              ${i.size ? `<div class="ci-meta">Size: ${i.size}</div>` : ""}
              <div class="ci-price">${money(i.price)}</div>
              <div class="qty">
                <button aria-label="decrease" data-q="-" data-k="${i.key}">−</button>
                <span>${i.qty}</span>
                <button aria-label="increase" data-q="+" data-k="${i.key}">+</button>
              </div>
              <button class="ci-remove" data-rm="${i.key}">Remove</button>
            </div>
            <div class="ci-price">${money(i.price * i.qty)}</div>
          </div>`
          )
          .join("");
      }
      if (totalEl) totalEl.textContent = money(this.total());
      const checkoutBtn = document.getElementById("checkoutBtn");
      if (checkoutBtn) checkoutBtn.disabled = !this.items.length;
    },
  };
  window.Cart = Cart;

  /* Drawer open/close */
  const overlay = document.getElementById("cartOverlay");
  const drawer = document.getElementById("cartDrawer");
  function openDrawer() {
    if (!drawer) return;
    drawer.classList.add("open");
    overlay && overlay.classList.add("show");
  }
  function closeDrawer() {
    if (!drawer) return;
    drawer.classList.remove("open");
    overlay && overlay.classList.remove("show");
  }
  window.openCart = openDrawer;
  window.closeCart = closeDrawer;

  document.querySelectorAll(".cart-btn").forEach((b) =>
    b.addEventListener("click", (e) => {
      e.preventDefault();
      openDrawer();
    })
  );
  document.getElementById("cartClose")?.addEventListener("click", closeDrawer);
  overlay?.addEventListener("click", closeDrawer);
  document.addEventListener("keydown", (e) => {
    if (e.key === "Escape") closeDrawer();
  });

  // Drawer qty / remove (event delegation)
  document.getElementById("cartBody")?.addEventListener("click", (e) => {
    const q = e.target.closest("[data-q]");
    const rm = e.target.closest("[data-rm]");
    if (q) Cart.changeQty(q.dataset.k, q.dataset.q === "+" ? 1 : -1);
    if (rm) Cart.remove(rm.dataset.rm);
  });

  // Checkout (front-end demo — ready to wire to Stripe)
  document.getElementById("checkoutBtn")?.addEventListener("click", () => {
    if (!Cart.items.length) return;
    window.showToast("Checkout ready — connect Stripe to go live");
    // Placeholder: this is where a Stripe Checkout session would be created.
    // e.g. fetch('/create-checkout-session', {method:'POST', body: JSON.stringify(Cart.items)})
  });

  Cart.render();

  /* ---------- Footer year & newsletter ---------- */
  const y = document.getElementById("year");
  if (y) y.textContent = new Date().getFullYear();
  document.querySelectorAll("[data-newsletter]").forEach((f) =>
    f.addEventListener("submit", (e) => {
      e.preventDefault();
      f.reset();
      window.showToast("You're on the list. Welcome to the block.");
    })
  );
})();
