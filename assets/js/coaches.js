/* ============================================================
   COACHES — renders from window.BBG_DATA.coaches (CMS-driven)
   ============================================================ */
(function () {
  "use strict";
  const grid = document.getElementById("coachGrid");
  if (!grid) return;
  const items = (window.BBG_DATA && window.BBG_DATA.coaches) || [];

  const portrait = (initials, tone) => {
    const bg = tone === "blue" ? "#111a33" : tone === "gold" ? "#2a2210" : "#161616";
    const fg = tone === "blue" ? "#4f74ff" : "#d7a53a";
    const id = (initials || "X").replace(/\W/g, "");
    return `<svg viewBox="0 0 300 400" preserveAspectRatio="xMidYMid slice" style="width:100%;height:100%">
      <defs><linearGradient id="g${id}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${bg}"/><stop offset="1" stop-color="#0b0b0d"/></linearGradient></defs>
      <rect width="300" height="400" fill="url(#g${id})"/>
      <circle cx="150" cy="150" r="66" fill="none" stroke="${fg}" stroke-width="2" opacity=".5"/>
      <path d="M150 96 a54 54 0 0 1 54 54 a54 54 0 0 1 -108 0 a54 54 0 0 1 54 -54" fill="${fg}" opacity=".12"/>
      <text x="150" y="172" fill="${fg}" font-family="Anton, Impact, sans-serif" font-size="64" text-anchor="middle" letter-spacing="2">${initials || ""}</text>
    </svg>`;
  };

  const visual = (c) =>
    c.photo
      ? `<img src="${c.photo}" alt="${c.name}" style="width:100%;height:100%;object-fit:cover">`
      : portrait(c.initials, c.tone);

  grid.innerHTML = items.map((c) => `<figure class="coach">
      ${visual(c)}
      <figcaption class="ci"><div class="role">${c.role || ""}</div><h3>${c.name || ""}</h3><div class="rec">${c.record || ""}</div></figcaption>
    </figure>`).join("");
})();
