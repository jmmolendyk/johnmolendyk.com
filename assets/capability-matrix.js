/* Capability matrix: cell selection, roving keyboard focus, and mobile stage tabs. No dependencies. */
(function () {
  var root = document.getElementById("cm");
  if (!root) return;

  /* ---- desktop matrix ---- */
  var cells = Array.prototype.slice.call(root.querySelectorAll(".cm-cell"));
  var detail = document.getElementById("cm-detail");
  var rows = 0, cols = 0;
  cells.forEach(function (b) {
    rows = Math.max(rows, +b.dataset.r + 1);
    cols = Math.max(cols, +b.dataset.c + 1);
  });
  function at(r, c) {
    return cells.filter(function (b) { return +b.dataset.r === r && +b.dataset.c === c; })[0];
  }
  function pips(n) {
    var s = '<span class="cm-pips" aria-hidden="true">';
    for (var i = 0; i < 3; i++) s += '<i class="' + (i < n ? "on" : "") + '"></i>';
    return s + "</span>";
  }
  function levelClass(b) {
    return b.className.match(/cm-(primary|supporting|context)/)[0];
  }
  function select(b) {
    cells.forEach(function (x) {
      x.setAttribute("aria-pressed", x === b ? "true" : "false");
    });
    detail.className = "cm-detail " + levelClass(b);
    detail.innerHTML = "";
    var path = document.createElement("p"); path.className = "cm-detail-path";
    path.textContent = b.dataset.disc.replace(/&amp;/g, "&") + " / " + b.dataset.stage;
    var h = document.createElement("h3"); h.textContent = b.dataset.act;
    var d = document.createElement("p"); d.className = "cm-detail-desc"; d.textContent = b.dataset.desc;
    var l = document.createElement("p"); l.className = "cm-detail-level";
    l.innerHTML = pips(+b.dataset.n);
    var t = document.createElement("span"); t.textContent = b.dataset.level; l.appendChild(t);
    detail.appendChild(path); detail.appendChild(h); detail.appendChild(d); detail.appendChild(l);
  }
  function focusCell(b) {
    cells.forEach(function (x) { x.tabIndex = x === b ? 0 : -1; });
    b.focus();
  }
  cells.forEach(function (b) {
    b.addEventListener("click", function () { select(b); focusCell(b); });
    b.addEventListener("keydown", function (e) {
      var r = +b.dataset.r, c = +b.dataset.c, n = null;
      if (e.key === "ArrowRight") n = at(r, Math.min(c + 1, cols - 1));
      else if (e.key === "ArrowLeft") n = at(r, Math.max(c - 1, 0));
      else if (e.key === "ArrowDown") n = at(Math.min(r + 1, rows - 1), c);
      else if (e.key === "ArrowUp") n = at(Math.max(r - 1, 0), c);
      else if (e.key === "Home") n = e.ctrlKey ? at(0, 0) : at(r, 0);
      else if (e.key === "End") n = e.ctrlKey ? at(rows - 1, cols - 1) : at(r, cols - 1);
      if (n) { e.preventDefault(); focusCell(n); }
    });
  });

  /* ---- mobile stage tabs ---- */
  var tabs = Array.prototype.slice.call(root.querySelectorAll(".cm-tab"));
  var panels = Array.prototype.slice.call(root.querySelectorAll(".cm-panel"));
  function showTab(i, focus) {
    tabs.forEach(function (t, k) {
      t.setAttribute("aria-selected", k === i ? "true" : "false");
      t.tabIndex = k === i ? 0 : -1;
    });
    panels.forEach(function (p, k) { p.hidden = k !== i; });
    if (focus) tabs[i].focus();
  }
  tabs.forEach(function (t, i) {
    t.addEventListener("click", function () { showTab(i, false); });
    t.addEventListener("keydown", function (e) {
      var n = null;
      if (e.key === "ArrowRight") n = (i + 1) % tabs.length;
      else if (e.key === "ArrowLeft") n = (i - 1 + tabs.length) % tabs.length;
      else if (e.key === "Home") n = 0;
      else if (e.key === "End") n = tabs.length - 1;
      if (n !== null) { e.preventDefault(); showTab(n, true); }
    });
  });
})();
