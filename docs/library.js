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
  if (picker.dataset.start) {
    picker.querySelector(`[data-pick="${picker.dataset.start}"]`).click();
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

// Every activity supplements the full, static worked example in its guide.
function addChoices(figure, render) {
  const buttons = Array.from(figure.querySelectorAll(".lab-controls button"));
  function select(index) {
    buttons.forEach((b, i) => b.setAttribute("aria-pressed", String(i === index)));
    render(index, buttons[index]);
  }
  buttons.forEach((b, i) => b.addEventListener("click", () => select(i)));
  select(0);
  figure.hidden = false;
}

const postits = document.getElementById("postits");
if (postits) {
  // Each row describes the stacks visible in the video. The alternate branch
  // starts after Pink leaves, independently of the actual final.
  const stages = [
    [[7, 5, 5, 3], "Pink is last", "Only the top color counts. Blue and Green are tied, but Pink has fewer votes than either."],
    [[8, 5, 6, 0], "Blue is last", "One Pink vote moves to Purple and one to Green. The Pink-only ballot stops."],
    [[9, 0, 8, 0], "Purple wins 9–8", "Two Blue votes go to Green and one to Purple. Both Blue → Pink stacks stop. Purple has 45% of the original 20."],
    [[9, 10, 0, 0], "What if? Blue wins 10–9", "Go back to the second round. Removing Green instead would give Blue five more votes and Purple one. The rule actually removes Blue."]
  ];
  addChoices(postits, index => {
    const [votes, result, why] = stages[index];
    const active = votes.reduce((a, b) => a + b, 0);
    const totals = [...votes, 20 - active];
    const description = [];
    postits.querySelectorAll(".stack").forEach((row, i) => {
      const n = totals[i];
      description.push(row.querySelector("b").textContent + " " + n);
      row.querySelector("strong").textContent = n;
      row.querySelector("span").replaceChildren(...Array.from({length:n}, () => document.createElement("i")));
    });
    document.getElementById("stack-totals").textContent = description.join(", ") + ". ";
    document.getElementById("stack-result").textContent = result + " · " + active +
      " active · " + (Math.floor(active / 2) + 1) + " needed";
    document.getElementById("stack-explain").textContent = why;
  });
}

const majority = document.getElementById("majority-lab");
if (majority) {
  const slider = document.getElementById("dropout");
  const bars = majority.querySelectorAll(".majority-bar span");
  function percentage() {
    const inactive = Number(slider.value) * 10;
    const active = 1000 - inactive;
    const winner = active * 55 / 100;
    const other = active - winner;
    [winner, other, inactive].forEach((n, i) => bars[i].style.flex = n);
    slider.setAttribute("aria-valuetext", slider.value + " percent inactive");
    document.getElementById("inactive-rate").textContent = slider.value + "% inactive";
    document.getElementById("final-counts").textContent = "Ana " + winner + " · Bo " +
      other + " · Inactive " + inactive;
    document.getElementById("initial-share").textContent = "Ana wins " + (winner / 10).toFixed(1) +
      "% of all votes";
    document.getElementById("majority-note").textContent = "She wins 55% of " + active.toLocaleString("en-US") +
      " active votes. " + (winner >= 501 ? "That also clears the original majority threshold of 501." :
      "She needs " + (501 - winner) + " more votes to reach the original majority of 501.");
  }
  slider.addEventListener("input", percentage);
  document.getElementById("reset-majority").addEventListener("click", () => {
    slider.value = slider.defaultValue;
    percentage();
  });
  percentage();
  majority.hidden = false;
}

function labelBar(el, label, votes) {
  el.textContent = label + " " + votes;
  el.style.flex = votes;
}

const reversal = document.getElementById("reversal");
if (reversal) {
  addChoices(reversal, moved => {
    const x = 6 + moved, y = 6 - moved, z = 5;
    document.getElementById("move-ballots").textContent = moved === 0 ?
      "Both voters start with Y → Z → X." : moved === 1 ?
      "One voter switches to X → Y → Z. The other keeps Y → Z → X." :
      "Both voters now rank X → Y → Z.";
    reversal.querySelectorAll(".ballot-bar span").forEach((el, i) =>
      labelBar(el, "XYZ"[i], [x,y,z][i]));
    let why, result;
    if (y > z) {
      why = "Z leaves first. All five Z votes transfer to X.";
      result = "X wins " + (x + z) + "–" + y + " against Y";
    } else if (y < z) {
      why = "Y leaves first. All four remaining Y votes transfer to Z.";
      result = "Z wins " + (z + y) + "–" + x + " against X";
    } else {
      why = "Y and Z tie for last. The tie rule matters. If Z leaves, X wins 12–5. If Y leaves, Z wins 10–7.";
      result = "Either X or Z can win";
    }
    document.getElementById("move-explain").textContent = why;
    document.getElementById("move-result").textContent = result;
  });
}

const squeeze = document.getElementById("squeeze");
if (squeeze) {
  const slider = document.getElementById("transfers");
  let left, center, right;
  function transfer() {
    const toLeft = Number(slider.value), toRight = center - toLeft;
    const l = left + toLeft, r = right + toRight;
    slider.setAttribute("aria-valuetext", toLeft + " to Left, " + toRight + " to Right");
    document.getElementById("to-left").textContent = toLeft + " to Left";
    document.getElementById("to-right").textContent = toRight + " to Right";
    labelBar(document.getElementById("left-final"), "Left", l);
    labelBar(document.getElementById("right-final"), "Right", r);
    document.getElementById("squeeze-result").textContent = l === r ? "Final tie · 50–50" :
      (l > r ? "Left" : "Right") + " wins " + Math.max(l,r) + "–" + Math.min(l,r);
  }
  slider.addEventListener("input", transfer);
  addChoices(squeeze, (_, button) => {
    const split = button.dataset.split.split(",").map(Number);
    [left, center, right] = split;
    slider.max = center;
    slider.value = split[3];
    ["left", "center", "right"].forEach((name,i) => {
      const count = document.getElementById(name + "-count");
      count.textContent = split[i];
      count.nextElementSibling.style.height = split[i] * 3 + "px";
    });
    document.getElementById("pair-summary").textContent = "In direct contests, Center beats Left " +
      (100 - left) + "–" + left + " and Right " + (100 - right) + "–" + right + ".";
    transfer();
  });
}
