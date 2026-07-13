/* ============================================================
   FORMS — contact form (front-end demo, ready to connect)
   ============================================================ */
(function () {
  "use strict";
  const f = document.getElementById("contactForm");
  if (!f) return;
  f.addEventListener("submit", (e) => {
    e.preventDefault();
    const first = new FormData(f).get("first") || "";
    f.reset();
    window.showToast("Message sent — we'll hit you back soon" + (first ? ", " + first : ""));
    // Wire to Formspree / your email / CRM:
    // fetch("https://formspree.io/f/XXXX", {method:"POST", body:new FormData(f)})
  });
})();
