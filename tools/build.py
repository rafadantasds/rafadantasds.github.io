#!/usr/bin/env python3
"""Gera as páginas HTML do portfólio a partir dos textos abaixo.

Uso:  python3 tools/build.py      (roda a partir da pasta do site)

As páginas geradas são HTML comum: dá para editar direto no .html também,
mas lembre que rodar este script de novo sobrescreve as edições feitas à mão.
"""
import json, os, html
from icons import LINKEDIN, BEHANCE, TOOLS, LB_FECHAR, LB_ANT, LB_PROX
import cases

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EMAIL = "irafsdantas@gmail.com"
LINKEDIN_URL = "https://www.linkedin.com/in/imrafadantas"
BEHANCE_URL = "https://www.behance.net/rafaeladesouz2"
CURRICULO = "https://drive.google.com/file/d/1YAuxtRznEQOd2TEJ6hxHHZdCjm5hAq_l/view?usp=sharing"
SITE_URL = ""  # quando tiver domínio, coloque aqui (ex.: https://rafadantas.com.br)

e = html.escape

def img(p, h, alt="", cls="", lazy=True, ext="webp"):
    c = f' class="{cls}"' if cls else ""
    return f'<img src="{p}assets/img/{h}.{ext}" alt="{e(alt)}"{c}{" loading=\"lazy\" decoding=\"async\"" if lazy else ""}>'

def seta():
    return '<span class="seta" aria-hidden="true"></span>'

def estrela():
    return '<span class="estrela" aria-hidden="true">✦</span>'

# ---------------------------------------------------------------- dados
PROJETOS = [
    dict(slug="ecoperto", nome="EcoPerto", cat="UX/UI", filtro="uxui", capa="71cfe5e3",
         desc="Plataforma que conecta moradores, catadores, comércios e empresas para facilitar a coleta seletiva nas periferias.",
         tags=["Pesquisa", "Design system"]),
    dict(slug="bebe-seguro", nome="Bebê Seguro", cat="UX/UI", filtro="uxui", capa="296169b6",
         desc="App de apoio a pais e mães nos primeiros cuidados com o bebê, com primeiros socorros em realidade aumentada.",
         tags=["Pesquisa", "RA", "3D"]),
    dict(slug="tokki", nome="Tokki", cat="UX/UI · Produto", filtro="uxui", capa="7d44574b",
         desc="Brinquedo sensorial físico-digital que ajuda crianças de 5 a 8 anos a identificar e nomear o que sentem, com um app que aproxima os pais.",
         tags=["Pesquisa", "Físico-digital"]),
    dict(slug="mytholore", nome="MythoLore", cat="UX/UI", filtro="uxui", capa="f23533bd",
         desc="Plataforma web de storytelling interativo com mitos gregos: histórias ilustradas e quiz, pensada para escolas.",
         tags=["Web", "Storytelling"]),
    dict(slug="santara", nome="Santara", cat="Freelance · Branding", filtro="branding", capa="1ac22f1e",
         desc="Identidade visual e e-commerce para uma loja de roupas indianas, unindo a cultura indiana e a nordestina.",
         tags=["Identidade visual", "Site"]),
    dict(slug="maracatu", nome="Maracatu", cat="Acadêmico · Branding", filtro="branding", capa="68b0ad84",
         desc="Marca de cachaças com sabores amazônicos, \"a bebida das lendas\", do rótulo à landing page.",
         tags=["Ilustração", "Landing page"]),
]
PROJ = {p["slug"]: p for p in PROJETOS}

ILUSTRACOES = [
    dict(nome="Blood in the Wine", h="40f63a65"),
    dict(nome="Iandara", h="1fabec47"),
    dict(nome="Dragon in the forest", h="c8f5e2e4"),
    dict(nome="Toco", h="9cb4822d"),
    dict(nome="Mother of all", h="5761103e"),
]

# ---------------------------------------------------------------- partes comuns
def head(p, titulo, desc, css_extra="", pagina=""):
    url = f"{SITE_URL}/{pagina}" if SITE_URL else ""
    og_img = f'<meta property="og:image" content="{SITE_URL}/assets/img/og.jpg">' if SITE_URL else ""
    canon = f'<link rel="canonical" href="{url}">' if url else ""
    return f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(titulo)}</title>
<meta name="description" content="{e(desc)}">
<meta name="theme-color" content="#5A189A">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(titulo)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:locale" content="pt_BR">
{og_img}{canon}
<link rel="icon" href="{p}assets/svg/favicon.svg" type="image/svg+xml">
<link rel="preload" href="{p}assets/fonts/bricolage.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{p}assets/fonts/manrope.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{p}css/style.css">{css_extra}
<script defer src="{p}js/main.js"></script>
</head>
"""

NAV_ITENS = [("projetos", "Projetos", "projetos.html"), ("sobre", "Sobre", "sobre.html"), ("ilustracoes", "Ilustrações", "ilustracoes.html")]

def nav(p, ativo=""):
    links = "".join(
        f'<a class="nav-link" href="{p}{href}"{" aria-current=\"page\"" if k == ativo else ""}>{t}</a>'
        for k, t, href in NAV_ITENS)
    menu_links = [("inicio", "Início", "index.html")] + NAV_ITENS
    mlinks = "".join(
        f'<a href="{p}{href}"{" aria-current=\"page\"" if k == ativo else ""}><span>{t}</span>{seta()}</a>'
        for k, t, href in menu_links)
    return f"""<body>
<a class="pular" href="#conteudo">Pular para o conteúdo</a>
<header class="nav" role="banner">
  <a class="nav-logo" href="{p}index.html" aria-label="Rafa Dantas, página inicial"><img src="{p}assets/svg/logo.svg" alt="" width="106" height="42"></a>
  <nav class="nav-links" aria-label="Principal">
    {links}
    <a class="btn btn-primario" href="mailto:{EMAIL}">Contato</a>
  </nav>
  <button class="nav-burger" type="button" aria-label="Abrir menu" aria-expanded="false" aria-controls="menu"><span></span></button>
</header>
<div class="menu" id="menu" role="dialog" aria-modal="true" aria-label="Menu" inert>
  <div class="menu-topo">
    <a class="nav-logo" href="{p}index.html" aria-label="Rafa Dantas, página inicial"><img src="{p}assets/svg/logo.svg" alt="" width="106" height="42"></a>
    <button class="menu-fechar" type="button" aria-label="Fechar menu"></button>
  </div>
  <nav class="menu-links" aria-label="Menu do celular">{mlinks}</nav>
  {img(p, "8d5f1fd6", "", "menu-agua")}
  <div class="menu-contato">
    <p class="mao">vamos conversar? {estrela()}</p>
    <a class="btn btn-destaque" href="mailto:{EMAIL}">Enviar email</a>
    <a class="btn btn-secundario" href="{LINKEDIN_URL}" target="_blank" rel="noopener">LinkedIn</a>
    <a class="btn btn-secundario" href="{BEHANCE_URL}" target="_blank" rel="noopener">Behance</a>
  </div>
  <p class="menu-email">{EMAIL}</p>
</div>
"""

def rodape(p):
    return f"""<footer class="rodape">
  <div class="wrap">
    <div class="rodape-topo">
      <div class="rodape-marca">
        <img src="{p}assets/svg/logo-rodape.svg" alt="Rafa Dantas" width="151" height="85">
        <p>designer digital, às vezes ilustradora</p>
      </div>
      <div class="rodape-cols">
        <nav class="rodape-col" aria-label="Rodapé">
          <h2>NAVEGUE</h2>
          <a href="{p}projetos.html">Projetos</a>
          <a href="{p}sobre.html">Sobre</a>
          <a href="{p}ilustracoes.html">Ilustrações</a>
          <a href="mailto:{EMAIL}">Contato</a>
        </nav>
        <div class="rodape-col">
          <h2>REDES</h2>
          <a href="{LINKEDIN_URL}" target="_blank" rel="noopener">{LINKEDIN} LinkedIn</a>
          <a href="{BEHANCE_URL}" target="_blank" rel="noopener">{BEHANCE} Behance</a>
        </div>
      </div>
    </div>
    <hr>
    <div class="rodape-base">
      <p>© 2026 Rafa Dantas</p>
      <a class="rodape-email" href="mailto:{EMAIL}">{EMAIL}</a>
    </div>
  </div>
</footer>
"""

def fim():
    return "</body>\n</html>\n"

def contato(p, escuro=False, mao="vamos conversar?", titulo="Aberta a oportunidades em UX/UI",
            texto="Projetos com propósito, times que colaboram e bons desafios de produto.", grafismo="grafismo-contato.svg"):
    cls = "contato escuro" if escuro else "contato"
    return f"""<section class="{cls}" aria-labelledby="contato-titulo">
  <img class="grafismo" src="{p}assets/svg/{grafismo}" alt="" aria-hidden="true">
  <div class="wrap revela">
    <p class="mao">{mao} {estrela()}</p>
    <h2 id="contato-titulo">{titulo}</h2>
    <p>{texto}</p>
    <div class="botoes">
      <a class="btn btn-destaque" href="mailto:{EMAIL}">Enviar email</a>
      <a class="btn btn-secundario" href="{LINKEDIN_URL}" target="_blank" rel="noopener">LinkedIn</a>
    </div>
  </div>
</section>
"""

def card(p, pr, destaque=False, extra_cls="revela", titulo_tag="h3"):
    tags = "".join(f'<span class="tag">{e(t)}</span>' for t in pr["tags"])
    href = f'{p}projetos/{pr["slug"]}.html'
    if destaque:
        return f"""<a class="card card-destaque {extra_cls}" href="{href}" data-cat="{pr['filtro']}">
  <div class="card-corpo">
    <div class="card-img">{img(p, pr['capa'], '')}</div>
    <div class="card-info">
      <p class="mao">destaque {estrela()}</p>
      <p class="card-cat">{pr['cat']}</p>
      <{titulo_tag} class="card-titulo">{pr['nome']}</{titulo_tag}>
      <p class="card-desc">{e(pr['desc'])}</p>
      <div class="tags">{tags}</div>
      <div class="botoes"><span class="btn btn-primario">Ver estudo de caso {seta()}</span></div>
      <span class="card-cta card-cta-mobile">ver projeto <span aria-hidden="true">→</span></span>
    </div>
  </div>
</a>"""
    return f"""<a class="card {extra_cls}" href="{href}" data-cat="{pr['filtro']}">
  <div class="card-corpo">
    <div class="card-img">{img(p, pr['capa'], '')}</div>
    <div class="card-info">
      <p class="card-cat">{pr['cat']}</p>
      <{titulo_tag} class="card-titulo">{pr['nome']}</{titulo_tag}>
      <p class="card-desc">{e(pr['desc'])}</p>
      <div class="tags">{tags}</div>
      <span class="card-cta">ver projeto <span aria-hidden="true">→</span></span>
    </div>
  </div>
</a>"""

def miniaturas(p):
    itens = "".join(
        f'<button class="miniatura" type="button" data-ilu="{i}" aria-label="Ampliar {e(il["nome"])}">'
        f'<span class="moldura">{img(p, il["h"], "")}</span><span class="legenda">{e(il["nome"])}</span></button>'
        for i, il in enumerate(ILUSTRACOES))
    return f'<div class="miniaturas">{itens}</div>'

def lightbox(p, ver_galeria=True):
    dados = json.dumps([{"nome": il["nome"], "src": f'{p}assets/img/{il["h"]}.webp',
                         "alt": f'Ilustração "{il["nome"]}", de Rafa Dantas'} for il in ILUSTRACOES], ensure_ascii=False)
    vg = f'<a class="link-seta escuro ver-galeria" href="{p}ilustracoes.html">ver galeria completa {seta()}</a>' if ver_galeria else ""
    return f"""<div class="lightbox" id="lightbox" role="dialog" aria-modal="true" aria-label="Ilustração ampliada" inert>
  <figure><img src="" alt=""><figcaption></figcaption></figure>
  <button class="ctrl fechar" type="button" aria-label="Fechar">{LB_FECHAR}</button>
  <button class="ctrl anterior" type="button" aria-label="Ilustração anterior">{LB_ANT}</button>
  <button class="ctrl proxima" type="button" aria-label="Próxima ilustração">{LB_PROX}</button>
  {vg}
</div>
<script type="application/json" id="ilustracoes-dados">{dados}</script>
"""

def foto_sobre(p):
    return f"""<div class="foto-sobre">
  <div class="moldura">{img(p, "2af77be7", "Foto de Rafa Dantas")}</div>
  <p class="bilhete" aria-hidden="true">essa sou eu <span class="estrela">✦</span></p>
</div>"""

def escreve(nome, conteudo):
    caminho = os.path.join(ROOT, nome)
    os.makedirs(os.path.dirname(caminho), exist_ok=True)
    with open(caminho, "w", encoding="utf-8") as f:
        f.write(conteudo)
    print("ok", nome)

# ---------------------------------------------------------------- Home
def home():
    p = ""
    skills = ["UX DESIGN", "UI DESIGN", "WEB DESIGN", "DESIGN GRÁFICO", "BRANDING", "ILUSTRAÇÃO"]
    trilho = "".join(f"<span>{s}</span><img src=\"assets/svg/sep.svg\" alt=\"\">" for s in skills)
    return head(p, "Rafa Dantas · Designer digital (UX/UI)",
                "Portfólio de Rafa Dantas, designer digital focada em UX/UI, estudante de Design Digital na Anhembi Morumbi. Às vezes ilustradora.") + nav(p) + f"""
<main id="conteudo">
  <section class="wrap hero">
    <div class="hero-texto">
      <p class="mao">oi, eu sou a Rafa</p>
      <img class="hero-seta" src="assets/svg/seta-desenhada.svg" alt="" aria-hidden="true">
      <h1 class="t-hero">Designer digital.<br>Às vezes ilustradora.</h1>
      <p class="lead">Estudante de Design Digital na Anhembi Morumbi, focada em UX/UI, com um traço que aparece nos detalhes.</p>
      <div class="botoes">
        <a class="btn btn-primario" href="projetos.html">Ver projetos {seta()}</a>
        <a class="btn btn-secundario" href="{CURRICULO}" target="_blank" rel="noopener">Currículo</a>
      </div>
    </div>
    <div class="hero-agua">{img(p, "8d5f1fd6", "Água-viva roxa desenhada à mão, símbolo da marca Rafa Dantas", lazy=False)}</div>
  </section>

  <div class="faixa" aria-label="Áreas: UX design, UI design, web design, design gráfico, branding e ilustração" role="img">
    <div class="faixa-trilho" aria-hidden="true">{trilho}</div>
    <div class="faixa-trilho" aria-hidden="true">{trilho}</div>
    <div class="faixa-trilho" aria-hidden="true">{trilho}</div>
    <div class="faixa-trilho" aria-hidden="true">{trilho}</div>
  </div>

  <section class="wrap" style="padding-block:88px 72px" aria-labelledby="destaques-titulo">
    <div class="secao-topo">
      <h2 class="t-pagina" id="destaques-titulo">Projetos em destaque</h2>
      <a class="link-seta so-desktop" href="projetos.html">ver todos {seta()}</a>
      <p class="dica-deslize">3 estudos de caso · deslize para o lado →</p>
    </div>
    <div class="destaques">
      {card(p, PROJ["tokki"], destaque=True)}
      {card(p, PROJ["ecoperto"])}
      {card(p, PROJ["bebe-seguro"])}
    </div>
    <div class="pontos" aria-hidden="true"><span class="ativo"></span><span></span><span></span></div>
    <a class="btn btn-secundario ver-todos-mobile" href="projetos.html">Ver todos os projetos {seta()}</a>
  </section>

  <section class="escuro">
    <div class="wrap home-sobre">
      <div class="sobre-linha rastro-area">
        {foto_sobre(p)}
        <div class="texto">
          <p class="mao">muito prazer {estrela()}</p>
          <h2>Rafa Dantas</h2>
          <p class="frase">Design que começa pela escuta e termina na tela.</p>
          <p>Pesquiso, prototipo e cuido dos detalhes. Trago a ilustração como assinatura e gosto de problemas reais — acessibilidade, pesquisa com pessoas e interfaces que simplificam o dia a dia.</p>
          <a class="btn btn-secundario" href="sobre.html">Saiba mais sobre mim</a>
        </div>
      </div>
      <hr class="divisor">
      <div class="home-ilu">
        <div class="secao-topo">
          <div><p class="mao">fora da tela {estrela()}</p><h3>Ilustração</h3></div>
          <a class="link-seta escuro" href="ilustracoes.html">ver galeria {seta()}</a>
        </div>
        {miniaturas(p)}
      </div>
    </div>
  </section>

  {contato(p)}
</main>
""" + rodape(p) + lightbox(p) + fim()

# ---------------------------------------------------------------- Projetos
def projetos():
    p = ""
    n_ux = sum(1 for x in PROJETOS if x["filtro"] == "uxui")
    n_br = len(PROJETOS) - n_ux
    cards = "\n".join(card(p, pr, extra_cls="", titulo_tag="h2") for pr in PROJETOS)
    return head(p, "Projetos · Rafa Dantas", "Estudos de caso de UX/UI, produto e identidade visual de Rafa Dantas.", pagina="projetos.html") + nav(p, "projetos") + f"""
<main id="conteudo">
  <div class="wrap">
    <div class="pagina-topo">
      {img(p, "b39f0c71", "", "deco", lazy=False)}
      <a class="voltar" href="index.html"><span aria-hidden="true">←</span> Início</a>
      <h1 class="t-pagina">Tudo que já construí</h1>
      <p class="lead">Produto, pesquisa e identidade visual. Filtre pelo que interessa.</p>
      <div class="filtros" role="group" aria-label="Filtrar projetos">
        <button class="chip" type="button" data-filtro="todos" aria-pressed="true">Todos ({len(PROJETOS)})</button>
        <button class="chip" type="button" data-filtro="uxui" aria-pressed="false">UX/UI ({n_ux})</button>
        <button class="chip" type="button" data-filtro="branding" aria-pressed="false">Branding ({n_br})</button>
      </div>
      <p class="sr" id="filtro-status" aria-live="polite"></p>
    </div>
    <div class="grade">
{cards}
    </div>
  </div>
</main>
""" + rodape(p) + fim()

# ---------------------------------------------------------------- Sobre
def sobre():
    p = ""
    abordagem = [("pesquisa", "Entendo antes de criar", "Pesquisa com pessoas, personas, mapas de empatia e arquitetura da informação em cada projeto."),
                 ("prototipo", "Prototipo e testo", "Protótipos de alta fidelidade no Figma, interfaces centradas no usuário, ajustadas a cada rodada."),
                 ("visual", "Cuido do visual", "Identidades visuais completas no pacote Adobe — e ilustração como assinatura quando cabe.")]
    ab = "".join(f'<article class="card-abordagem revela"><img class="icone" src="assets/svg/ico-{i}.svg" alt=""><h3>{t}</h3><p>{d}</p></article>' for i, t, d in abordagem)
    ferr = "".join(f'<span class="tag">{svg} {e(n)}</span>' for n, svg in TOOLS.items())
    metodos = ["Pesquisa com usuários", "Personas", "Mapa de empatia", "Arquitetura da informação", "Wireframes",
               "Protótipo alta fidelidade", "Teste de usabilidade", "Animação 3D"]
    met = "".join(f'<span class="tag">{m}</span>' for m in metodos)
    tempo = [("Nov 2025 — atual", "Estágio em arte-final · Signcut", "Finalização de arte para produção, no dia a dia de uma operação real."),
             ("2024 — 2027", "Graduação em Design Digital · Anhembi Morumbi", "Foco em UX/UI, prototipagem e experiências digitais."),
             ("Freelance · 2 anos", "Branding · identidades visuais", "Duas marcas de ponta a ponta, do briefing às aplicações — entre elas, a da loja Santara."),
             ("Técnico · 3 anos", "Comunicação Visual · ETEC Albert Einstein", "Bases em design gráfico, criatividade e processos visuais.")]
    lt = "".join(f'<li><span class="quando">{q}</span><div><h3>{t}</h3><p>{d}</p></div></li>' for q, t, d in tempo)
    hobbies = [("games", "esq", "Games", "Onde eu descanso a cabeça e, sem querer, coleciono referências de interface, narrativa e direção de arte."),
               ("cozinhar", "dir", "Cozinhar", "Meu outro processo criativo: testar, provar e ajustar até a receita ficar do jeito certo."),
               ("musica", "esq", "Música", "Toco flauta e xilofone, e o próximo da lista é aprender teclado.")]
    hb = "".join(f'<article class="card-hobby {lado} revela"><div class="papel"><img class="icone" src="assets/svg/ico-{i}.svg" alt=""><h3>{t}</h3><p>{d}</p></div></article>' for i, lado, t, d in hobbies)
    return head(p, "Sobre · Rafa Dantas", "Rafa Dantas, designer digital com olhar de pesquisa. Trajetória, ferramentas, métodos e o que faz fora do Figma.", pagina="sobre.html") + nav(p, "sobre") + f"""
<main id="conteudo">
  <section class="wrap sobre-intro">
    <div class="texto">
      <p class="mao">oi, eu sou a Rafa</p>
      <img class="hero-seta" src="assets/svg/seta-desenhada.svg" alt="" aria-hidden="true">
      <h1>Designer digital<br>com olhar de pesquisa.</h1>
      <p class="lead">Estudante de Design Digital na Anhembi Morumbi. Me encontrei no UX/UI por acreditar que bom design escuta, testa e ajusta. Gosto de unir pesquisa, criatividade e estratégia para transformar problemas em experiências claras e acessíveis — e, de vez em quando, deixo a ilustração aparecer.</p>
      <div class="botoes">
        <a class="btn btn-primario" href="{CURRICULO}" target="_blank" rel="noopener">Baixar currículo</a>
        <a class="btn btn-secundario" href="projetos.html">Ver projetos</a>
      </div>
    </div>
    {foto_sobre(p)}
    {img(p, "8d5f1fd6", "", "agua-mini")}
  </section>

  <section class="faixa-lilas bloco" aria-labelledby="abordagem-t">
    <div class="wrap">
      <h2 class="t-secao" id="abordagem-t">Como eu trabalho</h2>
      <div class="grade-3">{ab}</div>
    </div>
  </section>

  <section class="skills" aria-labelledby="skills-t">
    <div class="wrap" style="display:flex;flex-direction:column;gap:28px;position:relative">
      <img class="rabisco" src="assets/svg/rabisco.svg" alt="" aria-hidden="true">
      <h2 class="t-secao" id="skills-t">Ferramentas e métodos</h2>
      <div class="skills-cols">
        <div><h3 class="rotulo">FERRAMENTAS</h3><div class="tags ferramentas">{ferr}</div></div>
        <div><h3 class="rotulo">MÉTODOS</h3><div class="tags">{met}</div></div>
      </div>
    </div>
  </section>

  <section class="bloco" aria-labelledby="trajetoria-t" style="padding-block:40px 48px">
    <div class="wrap" style="gap:20px">
      <h2 class="t-secao" id="trajetoria-t">Trajetória</h2>
      <ol class="linha-tempo">{lt}</ol>
    </div>
  </section>

  <section class="fora-figma" aria-labelledby="fora-t">
    <div class="wrap">
      <p class="mao">pra além das telas ✦</p>
      <h2 class="t-secao" id="fora-t">Fora do Figma</h2>
      <p class="lead">Quando não estou desenhando telas, estou desenhando de verdade. A ilustração é onde eu experimento cor, traço e personagem — e acaba voltando para os projetos como assinatura.</p>
      {miniaturas(p)}
      <a class="link-seta" href="ilustracoes.html">ver galeria {seta()}</a>
      <div class="hobbies">
        <p class="mao">e quando largo<br>o lápis…</p>
        {hb}
      </div>
    </div>
  </section>

  {contato(p, escuro=True, mao="bora trabalhar junto?", titulo="Vamos conversar",
           texto="Aberta a oportunidades em UX/UI, projetos colaborativos e boas conexões.", grafismo="grafismo-sobre.svg")}
</main>
""" + rodape(p) + lightbox(p) + fim()

# ---------------------------------------------------------------- Ilustrações
def ilustracoes():
    p = ""
    def c(i, altura):
        il = ILUSTRACOES[i]
        return (f'<button class="card-ilu revela" type="button" data-ilu="{i}" aria-label="Ampliar {e(il["nome"])}">'
                f'<span class="imagem" style="aspect-ratio:421/{altura}">{img(p, il["h"], "Ilustração " + il["nome"])}</span>'
                f'<span class="legenda"><span class="nome">{e(il["nome"])}</span>{estrela()}'
                f'<span class="ampliar">ampliar <span aria-hidden="true">→</span></span></span></button>')
    return head(p, "Ilustração & traço · Rafa Dantas", "Ilustrações de Rafa Dantas, a lápis e no digital.", pagina="ilustracoes.html") + nav(p, "ilustracoes") + f"""
<main id="conteudo">
  <section class="ilu-topo">
    <img class="tentaculos" src="assets/svg/tentaculos.svg" alt="" aria-hidden="true">
    <div class="wrap pagina-topo">
      <a class="voltar" href="index.html"><span aria-hidden="true">←</span> Início</a>
      <p class="mao">fora da tela {estrela()}</p>
      <h1 class="t-pagina">Ilustração &amp; traço</h1>
      <p class="lead" style="font-size:18px">O lado que não é produto. Desenho a lápis e no digital — e é daqui que sai a água-viva da minha marca.</p>
      <p class="info">5 ilustrações &nbsp;·&nbsp; clique em uma para ver em tela cheia</p>
    </div>
  </section>
  <div class="wrap galeria">
    <div class="coluna">{c(0, 706)}</div>
    <div class="coluna">{c(2, 340)}{c(4, 300)}</div>
    <div class="coluna">{c(1, 300)}{c(3, 340)}</div>
  </div>
  <section class="foco-cta">
    <img class="tentaculos esq" src="assets/svg/tentaculos.svg" alt="" aria-hidden="true">
    <img class="tentaculos dir" src="assets/svg/tentaculos.svg" alt="" aria-hidden="true">
    <div class="wrap">
      <h2>Mas o foco aqui é produto.</h2>
      <p>A ilustração é tempero. O trabalho de UX/UI está nos estudos de caso.</p>
      <div class="botoes"><a class="btn btn-primario" href="projetos.html">Ver estudos de caso {seta()}</a></div>
    </div>
  </section>
</main>
""" + rodape(p) + lightbox(p, ver_galeria=False) + fim()

# ---------------------------------------------------------------- 404
def nao_encontrada():
    p = "/"
    return head(p, "Página não encontrada · Rafa Dantas", "Essa página não existe.") + nav(p) + f"""
<main id="conteudo">
  <section class="wrap hero">
    <div class="hero-texto">
      <p class="mao">ops…</p>
      <h1 class="t-hero">Essa página<br>se perdeu no mar.</h1>
      <p class="lead">O link pode estar errado ou a página mudou de lugar.</p>
      <div class="botoes"><a class="btn btn-primario" href="/index.html">Voltar ao início {seta()}</a><a class="btn btn-secundario" href="/projetos.html">Ver projetos</a></div>
    </div>
    <div class="hero-agua">{img(p, "8d5f1fd6", "", lazy=False)}</div>
  </section>
</main>
""" + rodape(p) + fim()

if __name__ == "__main__":
    escreve("index.html", home())
    escreve("projetos.html", projetos())
    escreve("sobre.html", sobre())
    escreve("ilustracoes.html", ilustracoes())
    escreve("404.html", nao_encontrada())
    for slug, html_caso in cases.todas(globals()).items():
        escreve(f"projetos/{slug}.html", html_caso)
