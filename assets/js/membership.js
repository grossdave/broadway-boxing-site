/* ============================================================
   MEMBERSHIP — join buttons (front-end, ready to wire to Stripe)
   ============================================================ */
(function () {
  "use strict";
  document.querySelectorAll(".join-btn").forEach((b) =>
    b.addEventListener("click", () => {
      const plan = b.dataset.plan;
      window.showToast(plan + " selected — connect Stripe to finish signup");
      // Wire here: create a Stripe subscription Checkout session for `plan` / b.dataset.price
      // then redirect to the returned checkout URL.
      setTimeout(() => {
        window.location.href = "contact.html";
      }, 1400);
    })
  );
})();
