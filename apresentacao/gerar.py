"""Gera as duas versões da apresentação institucional a partir do mesmo texto.
index.html  -> sem valores (para divulgar)
valores.html -> com a página de valores, todos A DEFINIR
Uso: python -I gerar.py
"""
from pathlib import Path
AQUI = Path(__file__).resolve().parent
L = "../sistema/logo/"
I = "../img/"

def pe(n, total, t="palco"):
    cor = "preto" if t == "papel" else "papel"
    return f'<div class="slide__pe"><img src="{L}monograma-{cor}.svg" alt="" width="404" height="181"><span>Lucas Bacon · apresentação · {n}/{total}</span></div>'

def slides(com_valores):
    s = []
    s.append(("palco", f'''<div class="slide__fundo slide__fundo--feixe" style="right:4%"><img src="{I}lucas-bacon-ao-vivo.webp" alt="" width="1200" height="1800" style="object-position:50% 22%"></div>
<h1 class="nome"><img src="{L}assinatura-lucas-papel.svg" alt="Lucas" width="931" height="197"><img src="{L}assinatura-bacon-areia.svg" alt="Bacon" width="1024" height="201"></h1>
<p class="capa__frase">Cantor de Curitiba. Show ao vivo nas casas da cidade e em eventos particulares.</p>'''))
    s.append(("palco", f'''<div class="slide__fundo"><img src="{I}lucas-bacon-palco-pb.webp" alt="" width="1080" height="1920" style="object-position:50% 45%"></div>
<h2 class="t">Quem sobe no palco.</h2>
<p class="lead">Lucas Bacon canta ao vivo toda semana em Curitiba, em casas noturnas e em eventos fechados. A agenda muda de endereço; o nome e o show vão junto.</p>'''))
    s.append(("couro", f'''<div class="slide__fundo slide__fundo--couro"><img src="{I}lucas-bacon-palco-folks.webp" alt="" width="1100" height="1600" style="object-position:50% 60%"></div>
<h2 class="t">Onde ele já cantou.</h2>
<p class="lead">Só em novembro de 2026 foram nove datas, nestas casas:</p>
<p class="casas"><span>Cabruca</span><span>Folks</span><span>Gitano</span><span>Âmbar</span><span>Its</span><span>Eventos particulares</span></p>'''))
    s.append(("papel", '''<h2 class="t">Três formatos de show.</h2>
<div class="grade3">
<div class="item"><h3>Casa de show</h3><p>Noite na agenda da casa, aberta ao público.</p></div>
<div class="item"><h3>Evento particular</h3><p>Aniversário, casamento ou festa fechada para convidados.</p></div>
<div class="item"><h3>Evento de empresa</h3><p>Confraternização, lançamento ou ação com clientes.</p></div>
</div>
<p class="pendente">Duração, formação da banda e repertório: A DEFINIR com o Lucas</p>'''))
    s.append(("palco", f'''<div class="slide__fundo"><img src="{I}lucas-bacon-retrato-contratacao.webp" alt="" width="952" height="1535" style="object-position:50% 12%"></div>
<h2 class="t">O que vai junto.</h2>
<div class="grade3">
<div class="item"><h3>Show</h3><p>Voz ao vivo e repertório: A DEFINIR.</p></div>
<div class="item"><h3>Técnica</h3><p>Som, luz e palco necessários: A DEFINIR.</p></div>
<div class="item"><h3>Divulgação</h3><p>Aviso da data no Instagram @olucasbacon: A DEFINIR.</p></div>
</div>'''))
    if com_valores:
        s.append(("papel", '''<h2 class="t">Valores.</h2>
<p class="lead">Referência para orçamento. Os valores finais dependem de data, cidade e formato.</p>
<table class="tabela">
<thead><tr><th scope="col">Formato</th><th scope="col">Duração</th><th scope="col">Inclui</th><th scope="col">Valor</th></tr></thead>
<tbody>
<tr><td>Casa de show</td><td>A definir</td><td>A definir</td><td class="valor">R$ A definir</td></tr>
<tr><td>Evento particular</td><td>A definir</td><td>A definir</td><td class="valor">R$ A definir</td></tr>
<tr><td>Evento de empresa</td><td>A definir</td><td>A definir</td><td class="valor">R$ A definir</td></tr>
<tr><td>Fora de Curitiba</td><td>A definir</td><td>Deslocamento: a definir</td><td class="valor">R$ A definir</td></tr>
</tbody></table>
<p class="pendente">Condições de pagamento e reserva de data: A DEFINIR</p>'''))
    s.append(("palco", f'''<div class="slide__fundo slide__fundo--feixe" style="right:0"><img src="{I}lucas-bacon-palco-pb.webp" alt="" width="1080" height="1920" style="object-position:50% 52%"></div>
<h2 class="t">Para levar o show.</h2>
<p class="lead">Mande data, cidade e tipo de evento no Direct.</p>
<p style="margin-top:28px"><a class="contato" href="https://ig.me/m/olucasbacon">@olucasbacon</a></p>
<p class="lead" style="color:var(--tinta-suave)">Agenda e pedido de show: vejaseusite.com/lucasbacon</p>'''))
    return s

def pagina(com_valores):
    ss = slides(com_valores)
    n = len(ss)
    corpo = "\n".join(f'<section class="slide" id="s{i+1}" data-tema="{t}" aria-label="Página {i+1} de {n}">{pe(i+1, n, t)}\n{h}\n</section>' for i, (t, h) in enumerate(ss))
    nav = "".join(f'<a href="#s{i+1}" aria-label="Página {i+1}"></a>' for i in range(n))
    titulo = "Lucas Bacon · apresentação" + (" com valores" if com_valores else "")
    return f'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{titulo}</title>
<meta name="robots" content="noindex">
<link rel="icon" href="{L}monograma-couro.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@400;500;600&family=DM+Serif+Display&display=swap">
<link rel="stylesheet" href="../sistema/tokens.css?v=4">
<link rel="stylesheet" href="apresentacao.css?v=1">
</head>
<body>
<nav class="nav" aria-label="Páginas">{nav}</nav>
{corpo}
<script>
(function(){{var ls=[].slice.call(document.querySelectorAll('.nav a')),ss=[].slice.call(document.querySelectorAll('.slide'));
if('IntersectionObserver'in window){{var io=new IntersectionObserver(function(e){{e.forEach(function(x){{if(x.isIntersecting)ls.forEach(function(a){{a.setAttribute('aria-current',a.getAttribute('href')==='#'+x.target.id?'true':'false')}})}})}},{{threshold:.6}});ss.forEach(function(s){{io.observe(s)}})}}
document.addEventListener('keydown',function(e){{var d=e.key==='ArrowDown'||e.key==='PageDown'||e.key===' '?1:e.key==='ArrowUp'||e.key==='PageUp'?-1:0;if(!d)return;e.preventDefault();var y=window.scrollY,i=Math.round(y/window.innerHeight)+d;if(ss[i])ss[i].scrollIntoView()}})}})();
</script>
</body>
</html>
'''

(AQUI / "index.html").write_text(pagina(False), encoding="utf-8")
(AQUI / "valores.html").write_text(pagina(True), encoding="utf-8")
print("ok")
