/* Rafa Dantas — portfólio: interações do site */
(function () {
  "use strict";
  var reduz = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var $ = function (s, c) { return (c || document).querySelector(s); };
  var $$ = function (s, c) { return Array.prototype.slice.call((c || document).querySelectorAll(s)); };

  /* ---------- Navbar: fica mais sólida ao rolar ---------- */
  var nav = $(".nav");
  if (nav) {
    var aoRolar = function () { nav.classList.toggle("rolou", window.scrollY > 24); };
    window.addEventListener("scroll", aoRolar, { passive: true });
    aoRolar();
  }

  /* ---------- Menu do celular ---------- */
  var menu = $("#menu");
  var abrir = $(".nav-burger");
  if (menu && abrir) {
    var fechar = $(".menu-fechar", menu);
    var abre = function () {
      menu.classList.add("aberto"); menu.removeAttribute("inert");
      document.body.classList.add("menu-aberto");
      abrir.setAttribute("aria-expanded", "true");
      setTimeout(function () { fechar.focus(); }, 50);
    };
    var fecha = function () {
      menu.classList.remove("aberto"); menu.setAttribute("inert", "");
      document.body.classList.remove("menu-aberto");
      abrir.setAttribute("aria-expanded", "false");
      abrir.focus();
    };
    abrir.addEventListener("click", abre);
    fechar.addEventListener("click", fecha);
    $$("a", menu).forEach(function (a) { a.addEventListener("click", function () { document.body.classList.remove("menu-aberto"); }); });
    document.addEventListener("keydown", function (e) { if (e.key === "Escape" && menu.classList.contains("aberto")) fecha(); });
  }

  /* ---------- Aparecer ao rolar ---------- */
  var revelar = $$(".revela");
  if ("IntersectionObserver" in window && !reduz) {
    var io = new IntersectionObserver(function (ents) {
      ents.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add("visto"); io.unobserve(en.target); } });
    }, { rootMargin: "0px 0px -8% 0px", threshold: 0.05 });
    revelar.forEach(function (el) { io.observe(el); });
  } else {
    revelar.forEach(function (el) { el.classList.add("visto"); });
  }

  /* ---------- Filtros da página Projetos ---------- */
  var chips = $$(".chip[data-filtro]");
  if (chips.length) {
    var cards = $$(".grade .card");
    chips.forEach(function (chip) {
      chip.addEventListener("click", function () {
        var f = chip.getAttribute("data-filtro");
        chips.forEach(function (c) { c.setAttribute("aria-pressed", c === chip ? "true" : "false"); });
        cards.forEach(function (card) {
          var mostra = f === "todos" || (card.getAttribute("data-cat") || "").split(" ").indexOf(f) > -1;
          card.hidden = !mostra;
          if (mostra && !reduz) { card.classList.remove("entrando"); void card.offsetWidth; card.classList.add("entrando"); }
        });
        var status = $("#filtro-status");
        if (status) status.textContent = cards.filter(function (c) { return !c.hidden; }).length + " projetos";
      });
    });
  }

  /* ---------- Pontinhos do carrossel de destaques (celular) ---------- */
  var trilho = $(".destaques");
  var pontos = $$(".pontos span");
  if (trilho && pontos.length) {
    trilho.addEventListener("scroll", function () {
      var cards = trilho.children;
      var i = Math.round(trilho.scrollLeft / (cards[0].offsetWidth + 14));
      pontos.forEach(function (p, k) { p.classList.toggle("ativo", k === Math.min(i, pontos.length - 1)); });
    }, { passive: true });
  }

  /* ---------- Lightbox das ilustrações ---------- */
  var lb = $("#lightbox");
  if (lb) {
    var itens = JSON.parse($("#ilustracoes-dados").textContent);
    var img = $("img", lb), cap = $("figcaption", lb), atual = 0, origem = null;
    var mostra = function (i) {
      atual = (i + itens.length) % itens.length;
      img.src = itens[atual].src; img.alt = itens[atual].alt;
      cap.innerHTML = itens[atual].nome + ' <span class="estrela">✦</span>';
    };
    var abreLb = function (i, el) {
      origem = el; mostra(i);
      lb.classList.add("aberto"); lb.removeAttribute("inert");
      document.body.classList.add("menu-aberto");
      setTimeout(function () { $(".fechar", lb).focus(); }, 30);
    };
    var fechaLb = function () {
      lb.classList.remove("aberto"); lb.setAttribute("inert", "");
      document.body.classList.remove("menu-aberto");
      if (origem) origem.focus();
    };
    $$("[data-ilu]").forEach(function (b) {
      b.addEventListener("click", function () { abreLb(parseInt(b.getAttribute("data-ilu"), 10), b); });
    });
    $(".fechar", lb).addEventListener("click", fechaLb);
    $(".anterior", lb).addEventListener("click", function () { mostra(atual - 1); });
    $(".proxima", lb).addEventListener("click", function () { mostra(atual + 1); });
    lb.addEventListener("click", function (e) { if (e.target === lb) fechaLb(); });
    document.addEventListener("keydown", function (e) {
      if (!lb.classList.contains("aberto")) return;
      if (e.key === "Escape") fechaLb();
      if (e.key === "ArrowLeft") mostra(atual - 1);
      if (e.key === "ArrowRight") mostra(atual + 1);
    });
    var x0 = null;
    lb.addEventListener("touchstart", function (e) { x0 = e.touches[0].clientX; }, { passive: true });
    lb.addEventListener("touchend", function (e) {
      if (x0 === null) return;
      var dx = e.changedTouches[0].clientX - x0;
      if (Math.abs(dx) > 50) mostra(atual + (dx < 0 ? 1 : -1));
      x0 = null;
    });
  }

  /* ---------- Rastro do cursor no Sobre da Home ----------
     Ponto laranja segue o mouse e deixa uma linha lilás que vai sumindo.
     Só no desktop (mouse) e só se a pessoa não pediu menos movimento. */
  var area = $(".rastro-area");
  var finoPonteiro = window.matchMedia("(hover: hover) and (pointer: fine)").matches;
  if (area && finoPonteiro && !reduz) {
    var canvas = document.createElement("canvas");
    canvas.className = "rastro-canvas"; canvas.setAttribute("aria-hidden", "true");
    area.appendChild(canvas);
    var ponto = document.createElement("div");
    ponto.className = "rastro-ponto"; ponto.setAttribute("aria-hidden", "true");
    document.body.appendChild(ponto);
    var ctx = canvas.getContext("2d"), pts = [], dentro = false, mx = 0, my = 0, px = 0, py = 0, rodando = false;
    var VIDA = 700; // ms até a linha sumir
    var ajusta = function () {
      var r = area.getBoundingClientRect(), d = window.devicePixelRatio || 1;
      canvas.width = r.width * d; canvas.height = r.height * d;
      ctx.setTransform(d, 0, 0, d, 0, 0);
    };
    ajusta(); window.addEventListener("resize", ajusta);
    var quadro = function () {
      var agora = performance.now();
      px += (mx - px) * 0.35; py += (my - py) * 0.35;
      ponto.style.transform = "translate(" + px + "px," + py + "px)";
      var r = area.getBoundingClientRect();
      if (dentro) pts.push({ x: px - r.left, y: py - r.top, t: agora });
      pts = pts.filter(function (p) { return agora - p.t < VIDA; });
      ctx.clearRect(0, 0, canvas.width, canvas.height);
      ctx.lineCap = "round"; ctx.lineJoin = "round";
      for (var i = 1; i < pts.length; i++) {
        var vida = 1 - (agora - pts[i].t) / VIDA;
        ctx.strokeStyle = "rgba(201,180,255," + (vida * 0.9).toFixed(3) + ")";
        ctx.lineWidth = 1 + vida * 3.5;
        ctx.beginPath(); ctx.moveTo(pts[i - 1].x, pts[i - 1].y); ctx.lineTo(pts[i].x, pts[i].y); ctx.stroke();
      }
      if (dentro || pts.length) requestAnimationFrame(quadro); else rodando = false;
    };
    var liga = function () { if (!rodando) { rodando = true; requestAnimationFrame(quadro); } };
    area.addEventListener("mouseenter", function (e) {
      dentro = true; mx = px = e.clientX; my = py = e.clientY;
      area.classList.add("rastro-ativo"); ponto.classList.add("visivel"); liga();
    });
    area.addEventListener("mousemove", function (e) {
      mx = e.clientX; my = e.clientY;
      ponto.classList.toggle("grande", !!e.target.closest("a, button"));
    });
    area.addEventListener("mouseleave", function () {
      dentro = false; area.classList.remove("rastro-ativo"); ponto.classList.remove("visivel", "grande");
    });
  }

  /* ---------- Quiz do MythoLore ---------- */
  var quiz = $(".quiz-tela");
  if (quiz) {
    var fb = $(".quiz-feedback", quiz);
    $$(".resposta", quiz).forEach(function (b) {
      b.addEventListener("click", function () {
        if (b.hasAttribute("data-certa")) {
          b.classList.add("certa"); quiz.classList.add("feito");
          fb.textContent = "Isso! A inteligência de Odisseu era famosa.";
        } else {
          b.classList.remove("errada"); void b.offsetWidth; b.classList.add("errada");
          fb.textContent = "Quase. Tente outra resposta.";
        }
      });
    });
  }
})();
