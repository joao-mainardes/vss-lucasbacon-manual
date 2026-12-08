/* Lucas Bacon · manual 3.0 · interações */
(function () {
  'use strict';
  document.documentElement.classList.add('js');
  var $ = function (s, c) { return (c || document).querySelector(s); };
  var $$ = function (s, c) { return Array.prototype.slice.call((c || document).querySelectorAll(s)); };
  var calmo = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  function copia(txt, aviso) {
    var ok = function () { if (aviso) aviso.textContent = txt + ' copiado.'; };
    if (navigator.clipboard && window.isSecureContext) navigator.clipboard.writeText(txt).then(ok, function () { if (aviso) aviso.textContent = txt; });
    else if (aviso) aviso.textContent = txt;
  }

  // capa: o nome sobe e o feixe mira o cursor
  var capa = $('#topo'), capaFeixe = $('.capa__feixe');
  requestAnimationFrame(function () { requestAnimationFrame(function () { capa.classList.add('aceso'); }); });
  if (!calmo) capa.addEventListener('pointermove', function (e) {
    var r = capaFeixe.getBoundingClientRect();
    capaFeixe.style.setProperty('--ax', Math.max(28, Math.min(72, (e.clientX - r.left) / r.width * 100)) + '%');
  });

  // índice: marca o capítulo da vez
  var links = $$('#indice-lista a');
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (ents) {
      ents.forEach(function (en) {
        if (!en.isIntersecting) return;
        links.forEach(function (a) { a.setAttribute('aria-current', a.getAttribute('href') === '#' + en.target.id ? 'true' : 'false'); });
      });
    }, { rootMargin: '-40% 0px -55% 0px' });
    $$('.cap').forEach(function (c) { io.observe(c); });
  }

  // 3. cores
  var CORES = [
    ['Papel', '--lb-papel', '#f2ece2', 'Off-white · fundo principal · 40%'],
    ['Preto', '--lb-preto', '#0e0c0b', 'Palco · texto e fundo escuro · 30%'],
    ['Couro', '--lb-couro', '#6b4430', 'Marrom · destaque e fundo quente · 18%'],
    ['Cinza', '--lb-cinza', '#8b8580', 'Fumaça · grafismo e texto grande · 6%'],
    ['Azul', '--lb-azul', '#2f5d8a', 'Luz de palco · só ação e foco · 5%'],
    ['Branco', '--lb-branco', '#ffffff', 'Brilho · texto sobre o azul · 1%'],
    ['Areia', '--lb-areia', '#c39a74', 'Apoio · tinta de destaque sobre o preto'],
    ['Grafite', '--lb-grafite', '#57524d', 'Apoio · texto suave sobre o papel'],
    ['Azul claro', '--lb-azul-claro', '#9cc0e3', 'Apoio · azul sobre fundo escuro']
  ];
  var aviso = $('#copiado');
  $('#cores').innerHTML = CORES.map(function (c) {
    return '<button class="cor" type="button" data-hex="' + c[2] + '"><span class="cor__amostra" style="background:var(' + c[1] + ')"></span><b>' + c[0] + '</b><span>' + c[2] + ' · ' + c[1] + '</span><span>' + c[3] + '</span></button>';
  }).join('');
  $$('.cor').forEach(function (b) { b.addEventListener('click', function () { copia(b.dataset.hex, aviso); }); });

  // abas genéricas
  function abas(grupo, aoEscolher) {
    var bs = $$('.lb-aba', grupo);
    bs.forEach(function (b, i) {
      b.addEventListener('click', function () {
        bs.forEach(function (x) { x.setAttribute('aria-selected', x === b ? 'true' : 'false'); });
        aoEscolher(b, i);
      });
    });
  }

  // 4. escala tipográfica com texto do leitor
  var tester = $('#tester'), amostras = $$('.es');
  function escreve() { amostras.forEach(function (p) { p.textContent = tester.value || 'Onde encontro vocês esta semana?'; }); }
  tester.addEventListener('input', escreve); escreve();

  // 5. logotipo sobre fundos
  var FUNDO = { papel: ['#f2ece2', 'preto'], preto: ['#0e0c0b', 'papel'], couro: ['#6b4430', 'papel'], azul: ['#2f5d8a', 'branco'] };
  function pinta(f) {
    $$('#logos .logo__caixa').forEach(function (cx) {
      cx.style.backgroundColor = FUNDO[f][0];
      var img = $('img', cx);
      img.src = 'sistema/logo/' + img.dataset.arte + '-' + FUNDO[f][1] + '.svg';
    });
  }
  pinta('papel');
  abas($('#fundos'), function (b) { pinta(b.dataset.fundo); });

  // 6. tratamentos de foto
  abas($('#tratamentos'), function (b) {
    $$('#fotos img').forEach(function (img) { img.className = b.dataset.trat; });
  });

  // 7. gerador do feixe
  var gf = $('#g-feixe'), gax = $('#g-ax'), gval = $('#g-val');
  function mira() { gf.style.setProperty('--ax', gax.value + '%'); gval.textContent = gax.value + '%'; }
  gax.addEventListener('input', mira); mira();
  $$('#g-preenche input').forEach(function (r) {
    r.addEventListener('change', function () { gf.classList.toggle('azul', r.value === 'azul' && r.checked); gf.classList.toggle('couro', r.value === 'couro' && r.checked); });
  });

  // 8. grade
  var gb = $('#grade-btn'), grade = $('#grade');
  gb.addEventListener('click', function () {
    var on = grade.classList.toggle('ligada');
    gb.setAttribute('aria-pressed', on ? 'true' : 'false');
    gb.textContent = on ? 'Esconder a grade' : 'Mostrar a grade';
  });

  // 9. temas dos componentes
  abas($('#temas'), function (b) { $('#vitrine').setAttribute('data-tema', b.dataset.t); });

  // 10. demonstrações de movimento
  $$('.demo').forEach(function (d) {
    d.addEventListener('click', function () { d.classList.remove('roda'); void d.offsetWidth; d.classList.add('roda'); });
  });
  if (!calmo && 'IntersectionObserver' in window) {
    var io2 = new IntersectionObserver(function (ents) {
      ents.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add('roda'); io2.unobserve(en.target); } });
    }, { threshold: .6 });
    $$('.demo').forEach(function (d) { io2.observe(d); });
  }

  // 13. tokens: lidos do mesmo tokens.json que a landing usa
  var caixa = $('#tokens');
  fetch('sistema/tokens.json').then(function (r) { return r.json(); }).then(function (j) {
    var html = '';
    Object.keys(j.tokens).forEach(function (g) {
      Object.keys(j.tokens[g]).forEach(function (k) {
        var v = j.tokens[g][k];
        html += '<button class="tok" type="button" data-copia="var(--' + k + ')">' + (g === 'cor' ? '<i style="background:' + v + '"></i>' : '') +
          '<span><b>--' + k + '</b><span>' + v.replace(/</g, '&lt;') + '</span></span></button>';
      });
    });
    caixa.innerHTML = html;
    $$('.tok', caixa).forEach(function (b) { b.addEventListener('click', function () { copia(b.dataset.copia, null); $('b', b).textContent = 'copiado'; setTimeout(function () { $('b', b).textContent = b.dataset.copia.slice(4, -1); }, 1200); }); });
  }).catch(function () { caixa.innerHTML = '<p class="nota">Abra pelo endereço publicado para ver a lista de tokens.</p>'; });
})();
