// Tylko obsługa widoku: nawigacja, agenda i narysowanie wykresu z gotowej definicji.
(() => {
  const sections = [...document.querySelectorAll("main > section")];
  const links = [...document.querySelectorAll(".sidebar a")];
  const toggle = document.querySelector(".menu-toggle");
  const chart = document.getElementById("radar");
  const narrow = matchMedia("(max-width: 760px)");
  const reportTitle = document.title;
  let drawn = false;

  function drawChart() {
    if (!window.Plotly) {
      chart.textContent = "The chart could not be loaded. All values are in the table below.";
      chart.style.minHeight = "0";
      return;
    }
    const figure = JSON.parse(document.getElementById("radar-data").textContent);
    if (narrow.matches) {
      // Na telefonie zamiast pełnych pytań numery zgodne z tabelą pod wykresem.
      const axis = figure.layout.polar.angularaxis;
      axis.ticktext = axis.ticktext.map((text) => text.split(".")[0]);
      figure.layout.height = 420;
      figure.layout.margin = { l: 30, r: 30, t: 60, b: 30 };
    }
    Plotly.react(chart, figure.data, figure.layout, { responsive: true, displaylogo: false });
    drawn = true;
  }

  function setMenu(open) {
    document.body.classList.toggle("menu-closed", !open);
    toggle.setAttribute("aria-expanded", String(open));
    toggle.textContent = open ? "<" : ">";
    if (drawn && !chart.closest("section").hidden) Plotly.Plots.resize(chart);
  }

  function show() {
    const id = location.hash.slice(1);
    const current = sections.find((s) => s.id === id) || sections[0];
    sections.forEach((s) => { s.hidden = s !== current; });
    links.forEach((a) => {
      if (a.hash === "#" + current.id) a.setAttribute("aria-current", "page");
      else a.removeAttribute("aria-current");
    });
    document.title = `${current.dataset.title} – ${reportTitle}`;
    if (narrow.matches) setMenu(false);
    if (current.contains(chart)) drawChart();
    scrollTo(0, 0);
  }

  toggle.addEventListener("click", () => setMenu(document.body.classList.contains("menu-closed")));
  addEventListener("hashchange", show);
  narrow.addEventListener("change", () => {
    setMenu(!narrow.matches);
    if (!chart.closest("section").hidden) drawChart();
  });
  // Wydruk / PDF obejmuje wszystkie sekcje, więc wykres musi być narysowany.
  addEventListener("beforeprint", () => {
    sections.forEach((s) => { s.hidden = false; });
    drawChart();
  });
  addEventListener("afterprint", show);

  show();
})();
