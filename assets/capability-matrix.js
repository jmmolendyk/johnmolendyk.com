/* Matrix components (home capability matrix, Work evidence matrix):
   cell selection with a shared detail panel, roving keyboard focus, mobile stage tabs and discipline accordion.
   No dependencies. */
(function () {
  function markerHtml(mk) {
    var p = mk.split("-"), s;
    if (p[0] === "pips") {
      s = '<span class="cm-pips" aria-hidden="true">';
      for (var i = 0; i < 3; i++) s += '<i class="' + (i < +p[1] ? "on" : "") + '"></i>';
      return s + "</span>";
    }
    return '<span class="cm-sym ' + p[1] + '" aria-hidden="true"></span>';
  }

  function initMatrix(root) {
    var cells = Array.prototype.slice.call(root.querySelectorAll(".cm-cell"));
    var detail = root.querySelector(".cm-detail");
    var rows = 0, cols = 0;
    cells.forEach(function (b) {
      rows = Math.max(rows, +b.dataset.r + 1);
      cols = Math.max(cols, +b.dataset.c + 1);
    });
    function at(r, c) {
      return cells.filter(function (b) { return +b.dataset.r === r && +b.dataset.c === c; })[0];
    }
    function el(tag, cls, text) {
      var n = document.createElement(tag);
      if (cls) n.className = cls;
      if (text) n.textContent = text;
      return n;
    }
    function select(b) {
      cells.forEach(function (x) { x.setAttribute("aria-pressed", x === b ? "true" : "false"); });
      detail.className = "cm-detail " + b.className.match(/cm-(primary|supporting|context)/)[0];
      detail.innerHTML = "";
      detail.appendChild(el("p", "cm-detail-path", b.dataset.path));
      detail.appendChild(el("h3", "", b.dataset.act));
      detail.appendChild(el("p", "cm-detail-desc", b.dataset.desc));
      var l = el("p", "cm-detail-level");
      l.innerHTML = markerHtml(b.dataset.mk);
      l.appendChild(el("span", "", b.dataset.level));
      detail.appendChild(l);
      if (b.dataset.href) {
        var p = el("p", "cm-detail-link"), a = el("a", "", b.dataset.cta + "\u00a0");
        a.href = b.dataset.href;
        var arrow = el("span", "", "\u2192"); arrow.setAttribute("aria-hidden", "true");
        a.appendChild(arrow); p.appendChild(a); detail.appendChild(p);
      }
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

    /* mobile: stage tabs (home) */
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

    /* mobile: discipline accordion (Work evidence), one open at a time */
    var heads = Array.prototype.slice.call(root.querySelectorAll(".cm-acc-btn"));
    function openAcc(i) {
      heads.forEach(function (h, k) {
        h.setAttribute("aria-expanded", k === i ? "true" : "false");
        document.getElementById(h.getAttribute("aria-controls")).hidden = k !== i;
      });
    }
    heads.forEach(function (h, i) {
      h.addEventListener("click", function () {
        if (h.getAttribute("aria-expanded") === "true") return;
        openAcc(i);
      });
      h.addEventListener("keydown", function (e) {
        var n = null;
        if (e.key === "ArrowDown") n = (i + 1) % heads.length;
        else if (e.key === "ArrowUp") n = (i - 1 + heads.length) % heads.length;
        else if (e.key === "Home") n = 0;
        else if (e.key === "End") n = heads.length - 1;
        if (n !== null) { e.preventDefault(); heads[n].focus(); }
      });
    });
  }

  Array.prototype.forEach.call(document.querySelectorAll(".cm"), initMatrix);
})();
