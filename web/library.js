"use strict";
const picker = document.querySelector(".choices");
if (picker) {
  picker.hidden = false;
  for (const button of picker.querySelectorAll("button")) {
    button.addEventListener("click", () => {
      for (const other of picker.querySelectorAll("button")) {
        other.setAttribute("aria-pressed", String(other === button));
      }
      for (const result of document.querySelectorAll("[data-rule]")) {
        result.hidden = result.dataset.rule !== button.dataset.pick;
      }
    });
  }
}

const field = document.querySelector("#search");
if (field) {
  document.getElementById("find").hidden = false;
  const entries = Array.from(document.querySelectorAll(".entry"), el => ({
    el, text: (el.textContent + " " + el.dataset.text).toLowerCase()
  }));
  function filterGuides() {
    const terms = field.value.toLowerCase().trim().split(/\s+/);
    let shown = 0;
    for (const item of entries) {
      item.el.hidden = !terms.every(term => item.text.includes(term));
      if (!item.el.hidden) shown++;
    }
    for (const section of document.querySelectorAll(".group")) {
      section.hidden = !section.querySelector(".entry:not([hidden])");
    }
    document.getElementById("matches").textContent = field.value.trim()
      ? (shown ? shown + (shown === 1 ? " guide matches" : " guides match")
               : "No guides found. Try “ballot” or “Alaska”.")
      : "";
  }
  field.addEventListener("input", filterGuides);
  window.addEventListener("pageshow", filterGuides);
  filterGuides();
}
const extra = document.querySelector("#extra");
if (extra) {
  const total = document.querySelector("#extra-total");
  function updateFinal() {
    const additions = Number(extra.value);
    const status = ["Ava wins", "Tie · check the tie rule", "Ben wins"][additions];
    total.textContent = "Ava 12 · Ben " + (11 + additions) + " · Inactive " +
      (2 - additions) + " — " + status;
  }
  extra.addEventListener("change", updateFinal);
  extra.closest(".limit").hidden = false;
  updateFinal();
}
const observer = new ResizeObserver(entries => {
  for (const {target: pane} of entries) {
    const wide = pane.scrollWidth > pane.clientWidth + 1;
    pane.nextElementSibling.hidden = !wide;
    if (wide) pane.tabIndex = 0;
    else pane.removeAttribute("tabindex");
  }
});
for (const pane of document.querySelectorAll(".scroll")) {
  const hint = document.createElement("small");
  hint.className = "hint";
  hint.textContent = "Scroll sideways for all columns →";
  pane.after(hint);
  observer.observe(pane);
}
