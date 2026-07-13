/* ============================================================
   SCHEDULE — renders from window.BBG_DATA.schedule (CMS-driven)
   ============================================================ */
(function () {
  "use strict";
  const list = document.getElementById("scheduleList");
  if (!list) return;
  const SC = (window.BBG_DATA && window.BBG_DATA.schedule) || { types: {}, week: {} };
  const TYPES = SC.types || {};
  const WEEK = SC.week || {};
  const DAYS = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"];
  const FULLDAY = { Mon: "Monday", Tue: "Tuesday", Wed: "Wednesday", Thu: "Thursday", Fri: "Friday", Sat: "Saturday", Sun: "Sunday" };

  let activeType = "all";
  const jsDay = new Date().getDay();
  let activeDay = DAYS[(jsDay + 6) % 7];
  if (!WEEK[activeDay]) activeDay = DAYS.find((d) => WEEK[d]) || "Mon";

  const fWrap = document.getElementById("typeFilters");
  const chips = [["all", "All Classes"]].concat(Object.keys(TYPES).map((k) => [k, TYPES[k].label]));
  fWrap.innerHTML = chips.map(([k, l], i) => `<button class="chip${i === 0 ? " active" : ""}" data-type="${k}">${l}</button>`).join("");
  fWrap.addEventListener("click", (e) => {
    const c = e.target.closest(".chip"); if (!c) return;
    fWrap.querySelectorAll(".chip").forEach((x) => x.classList.remove("active"));
    c.classList.add("active"); activeType = c.dataset.type; render();
  });

  const dWrap = document.getElementById("dayTabs");
  dWrap.innerHTML = DAYS.map((d) => `<button class="day-tab${d === activeDay ? " active" : ""}" data-day="${d}">${d}</button>`).join("");
  dWrap.addEventListener("click", (e) => {
    const t = e.target.closest(".day-tab"); if (!t) return;
    dWrap.querySelectorAll(".day-tab").forEach((x) => x.classList.remove("active"));
    t.classList.add("active"); activeDay = t.dataset.day; render();
  });

  const spotsClass = (n) => (n <= 0 ? "full" : n <= 3 ? "low" : "");
  const spotsText = (n) => (n <= 0 ? "Waitlist" : n <= 3 ? n + " spots left" : n + " spots");

  function render() {
    let items = WEEK[activeDay] || [];
    if (activeType !== "all") items = items.filter((i) => i.type === activeType);
    if (!items.length) {
      list.innerHTML = `<div class="cart-empty" style="padding:60px 0"><p>No ${activeType === "all" ? "" : (TYPES[activeType] ? TYPES[activeType].label + " " : "")}classes on ${FULLDAY[activeDay]}. Try another day.</p></div>`;
      return;
    }
    list.innerHTML = items.map((i, idx) => {
      const T = TYPES[i.type] || { label: i.type, tag: "" };
      const tag = T.tag ? `<span class="tag-pill ${T.tag}">${T.tag === "youth" ? "Youth" : T.tag === "womens" ? "Women's" : "Open"}</span>` : "";
      const full = i.spots <= 0;
      return `<div class="slot" data-reveal data-d="${Math.min(idx, 4)}">
        <div class="time">${i.t}<small>${i.ap}</small></div>
        <div class="cls"><h4>${T.label}${tag}</h4><span>${FULLDAY[activeDay]} · 50–60 min</span></div>
        <div class="coach">${i.coach}</div>
        <div style="text-align:right">
          <div class="spots ${spotsClass(i.spots)}">${spotsText(i.spots)}</div>
          <div class="book" style="margin-top:8px"><button class="btn sm ${full ? "outline" : ""} book-btn"
            data-cls="${T.label}" data-day="${FULLDAY[activeDay]}" data-time="${i.t} ${i.ap}" data-coach="${i.coach}">${full ? "Join Waitlist" : "Book"}</button></div>
        </div>
      </div>`;
    }).join("");
    list.querySelectorAll("[data-reveal]").forEach((el) => el.classList.add("in"));
  }
  render();

  /* Booking modal */
  const overlay = document.getElementById("bookOverlay");
  const step1 = document.getElementById("bookStep1");
  const step2 = document.getElementById("bookStep2");
  const info = document.getElementById("bookInfo");
  const titleEl = document.getElementById("bookTitle");
  let current = {};
  function openBook(d) {
    current = d; titleEl.textContent = d.cls;
    info.innerHTML = `<b>${d.cls}</b><br>${d.day} · ${d.time} · with ${d.coach}`;
    step1.classList.remove("hide"); step2.classList.add("hide");
    document.getElementById("bookForm").reset(); overlay.classList.add("show");
  }
  const closeBook = () => overlay.classList.remove("show");
  list.addEventListener("click", (e) => {
    const b = e.target.closest(".book-btn"); if (!b) return;
    openBook({ cls: b.dataset.cls, day: b.dataset.day, time: b.dataset.time, coach: b.dataset.coach });
  });
  document.getElementById("bookClose").addEventListener("click", closeBook);
  document.getElementById("bookDone").addEventListener("click", closeBook);
  overlay.addEventListener("click", (e) => { if (e.target === overlay) closeBook(); });
  document.addEventListener("keydown", (e) => { if (e.key === "Escape") closeBook(); });
  document.getElementById("bookForm").addEventListener("submit", (e) => {
    e.preventDefault();
    const fd = new FormData(e.target);
    step1.classList.add("hide"); step2.classList.remove("hide");
    document.getElementById("bookConfirm").innerHTML =
      `We saved your spot in <b style="color:var(--gold)">${current.cls}</b> on <b>${current.day} at ${current.time}</b>. A confirmation is on its way to <b>${fd.get("email")}</b>. Arrive 15 minutes early to wrap up.`;
    // Ready to POST to a booking backend (Mindbody / Mariana Tek / custom) here.
  });
})();
