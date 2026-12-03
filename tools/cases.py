# Estudos de caso: conteúdo e montagem de cada página.
import html
e = html.escape
P = "../"

FONTES_CASO = """
<style>
@font-face{font-family:"Grandstander";src:url("../assets/fonts/grandstander-700.woff2") format("woff2");font-weight:700;font-display:swap}
@font-face{font-family:"Cause";src:url("../assets/fonts/cause-400.woff2") format("woff2");font-weight:400;font-display:swap}
@font-face{font-family:"Montserrat";src:url("../assets/fonts/montserrat-latin-400-normal.woff2") format("woff2");font-weight:400;font-display:swap}
@font-face{font-family:"Montserrat";src:url("../assets/fonts/montserrat-latin-800-normal.woff2") format("woff2");font-weight:800;font-display:swap}
@font-face{font-family:"Literata";src:url("../assets/fonts/literata-latin-400-normal.woff2") format("woff2");font-weight:400;font-display:swap}
@font-face{font-family:"Literata";src:url("../assets/fonts/literata-latin-700-normal.woff2") format("woff2");font-weight:700;font-display:swap}
@font-face{font-family:"Literata";src:url("../assets/fonts/literata-latin-600-italic.woff2") format("woff2");font-weight:600;font-style:italic;font-display:swap}
@font-face{font-family:"Neuton";src:url("../assets/fonts/neuton-latin-400-normal.woff2") format("woff2");font-weight:400;font-display:swap}
</style>"""

def todas(g):
    img, seta, estrela = g["img"], g["seta"], g["estrela"]
    PROJ, head, nav, rodape, fim, card, contato = g["PROJ"], g["head"], g["nav"], g["rodape"], g["fim"], g["card"], g["contato"]

    def I(h, alt=""):
        return img(P, h, alt)

    # ---------- blocos reutilizáveis ----------
    def topo(nome, tags, lead):
        t = "".join(f'<span class="tag">{e(x)}</span>' for x in tags)
        return f"""<div class="wrap caso-topo">
  <a class="voltar" href="../projetos.html"><span aria-hidden="true">←</span> Projetos</a>
  <div class="tags">{t}</div>
  <h1>{e(nome)}</h1>
  <p class="lead">{e(lead)}</p>
</div>"""

    def capa(h, alt):
        return f'<div class="wrap capa"><div class="img">{img(P, h, alt, lazy=False)}</div></div>'

    def overview(texto, meta):
        m = "".join(f"<div><dt>{k}</dt><dd>{e(v)}</dd></div>" for k, v in meta)
        return f"""<div class="wrap overview">
  <div class="texto revela"><h2 class="t-secao">O projeto</h2><p>{e(texto)}</p></div>
  <dl class="meta revela">{m}</dl>
</div>"""

    def desafio(d, o):
        return f"""<div class="wrap desafio">
  <div class="revela"><h2 class="t-sub">O desafio</h2><p>{e(d)}</p></div>
  <div class="revela"><h2 class="t-sub">O objetivo</h2><p>{e(o)}</p></div>
</div>"""

    def secao(titulo, inner, cls="", intro="", sid=""):
        i = f'<p>{e(intro)}</p>' if intro else ""
        head_ = f'<div class="intro revela"><h2 class="t-secao">{titulo}</h2>{i}</div>' if titulo else ""
        return f"""<section class="secao {cls}"{f' id="{sid}"' if sid else ''}>
  <div class="wrap">{head_}{inner}</div>
</section>"""

    def processo(passos, cols=3, extra=""):
        cards_ = "".join(f'<div class="passo revela"><strong>{e(t)}</strong><p>{e(d)}</p></div>' for t, d in passos)
        return secao("Como cheguei lá", f'<div class="grade-{cols}">{cards_}</div>{extra}', "lilas")

    def dados(titulo, itens):
        c = "".join(f'<div class="dado revela"><strong>{e(a)}</strong><p>{e(b)}</p></div>' for a, b in itens)
        return secao(titulo, f'<div class="grade-3">{c}</div>', "escura")

    def personas(itens, cols=2):
        c = ""
        for nome, desc, av in itens:
            avatar = f'<span class="avatar">{I(av)}</span>' if len(av) == 8 else f'<span class="avatar" aria-hidden="true">{av}</span>'
            c += f'<div class="persona revela">{avatar}<div><h3>{e(nome)}</h3><p>{e(desc)}</p></div></div>'
        grid = f'<div class="grade-{cols}">{c}</div>' if cols > 1 else c
        return secao("Para quem", grid)

    def duas(h1, h2, a1="", a2="", r=""):
        return f'<div class="duas-img"><div class="img-box {r} revela">{I(h1, a1)}</div><div class="img-box {r} revela">{I(h2, a2)}</div></div>'

    def tres(itens):
        return '<div class="tres-img">' + "".join(f'<div class="img-box revela">{I(h, a)}</div>' for h, a in itens) + '</div>'

    def larga(h, alt):
        return f'<div class="img-box img-larga revela">{I(h, alt)}</div>'

    def passos_num(itens):
        c = "".join(f'<div class="passo num-card revela"><span class="num" style="background:{bg};color:{cor}">{n}</span><h3>{e(t)}</h3><p>{e(d)}</p></div>'
                    for bg, cor, n, t, d in itens)
        return f'<div class="grade-4">{c}</div>'

    def friccoes(titulo, itens):
        c = "".join(f'<div class="friccao revela"><strong>{e(a)}</strong><p>{e(b)}</p></div>' for a, b in itens)
        return f'<div style="display:flex;flex-direction:column;gap:16px"><p class="friccoes-titulo">{titulo}</p><div class="grade-3">{c}</div></div>'

    def paleta(intro, cores):
        c = ""
        for nome, hx, desc, txt, borda in cores:
            b = f";border:1px solid {borda}" if borda else ""
            c += f'<div class="cor revela"><div class="amostra" style="background:{hx};color:{txt}{b}"><b>{e(nome)}</b><span>{hx.upper()}</span></div><p>{e(desc)}</p></div>'
        return f'<div style="display:flex;flex-direction:column;gap:16px"><h3 class="t-sub">Paleta</h3><p style="font-size:16px">{e(intro)}</p><div class="paleta" style="--n:{len(cores)}">{c}</div></div>'

    def fontes(itens):
        c = ""
        for ab, nome, rot, desc, bg in itens:
            c += f'<div class="fonte revela" style="background:{bg}">{ab}<div><h4>{e(nome)}</h4><span class="rotulo">{rot}</span><p>{e(desc)}</p></div></div>'
        return f'<div style="display:flex;flex-direction:column;gap:16px"><h3 class="t-sub">Tipografia</h3><div class="grade-2">{c}</div></div>'

    def resultado(titulo, texto, prox=None):
        inner = ""
        if prox:
            inner = '<div class="grade-3">' + "".join(f'<div class="prox-passo revela"><strong>{e(a)}</strong><p>{e(b)}</p></div>' for a, b in prox) + "</div>"
        return secao(titulo, inner, intro=texto)

    def botao(texto, url, tipo="primario"):
        return f'<a class="btn btn-{tipo}" href="{url}" target="_blank" rel="noopener">{texto} {seta()}</a>'

    def veja(slugs):
        c = "".join(card(P, PROJ[s], titulo_tag="h3") for s in slugs)
        return secao("Veja também", f'<div class="grade-2">{c}</div>', "lilas")

    def pagina(slug, desc_meta, corpo, fontes_extra=False):
        pr = PROJ[slug]
        return (head(P, f'{pr["nome"]} · Estudo de caso · Rafa Dantas', desc_meta, FONTES_CASO if fontes_extra else "", pagina=f"projetos/{slug}.html")
                + nav(P, "projetos") + '\n<main id="conteudo">\n' + corpo + "\n" + contato(P) + "</main>\n" + rodape(P) + fim())

    paginas = {}

    # ================================================================ Bebê Seguro
    funcoes = [("a0fe220b", "Emergência e hospitais", "Um toque chama a ambulância e avisa um contato de confiança. A mesma tela lista hospitais próximos, com atendimento presencial ou teleconsulta."),
               ("8a426529", "Primeiros socorros em RA", "Manobras como RCP e desengasgo em 3D, com instruções em texto e áudio para acompanhar sem precisar ler a tela."),
               ("f198abe2", "Fórum entre pais", "Um espaço para perguntar e trocar experiências com outros pais, sem depender só de grupos em redes sociais."),
               ("9de19c9d", "Perfil e autocuidado", "Dados do bebê, lembretes de consultas e vacinas, e um cantinho para a mãe cuidar de si, com dicas para lidar com o estresse.")]
    fn = "".join(f'<div class="funcao revela"><div class="tela"><div>{I(h, "Tela do app: " + t)}</div></div><h3>{e(t)}</h3><p>{e(d)}</p></div>' for h, t, d in funcoes)
    inclusao = "".join(f'<span class="tag">{t}</span>' for t in ["Gratuito", "Modo claro e escuro", "Linguagem simples", "Áudio guiado nas manobras"])
    paginas["bebe-seguro"] = pagina("bebe-seguro", "Estudo de caso Bebê Seguro: app de apoio a pais com primeiros socorros em realidade aumentada.", "\n".join([
        topo("Bebê Seguro", ["UX/UI", "Realidade aumentada", "Modelagem 3D"], "App de apoio a pais e mães nos primeiros cuidados com o bebê — com primeiros socorros em realidade aumentada."),
        capa("296169b6", "Telas do app Bebê Seguro"),
        overview("O Bebê Seguro foi criado para que mães e pais de primeira viagem se sintam mais confiantes nos cuidados com o bebê. Reúne manobras de primeiros socorros em realidade aumentada, dicas de amamentação e higiene, um fórum entre pais, teleconsulta e a busca pelo hospital mais próximo.",
                 [("MEU PAPEL", "Pesquisas, modelagem e animação 3D no Blender (o bebê e a mão das manobras em RA)."), ("CONTEXTO", "Acadêmico · 2024 · Design para Experiência"), ("EQUIPE", "Trabalho em grupo — 6 pessoas"), ("PALAVRAS-CHAVE", "RA · Interatividade · Inclusão · Maternidade")]),
        desafio("Mães e pais sem rede de apoio se preocupam com a saúde do bebê e não sabem como agir numa emergência. Uma frase das pesquisas resume o medo: “Tenho medo de não conseguir socorrer meu filho se algo acontecer.”",
                "Criar um app simples e acolhedor que ensine primeiros socorros na prática, usando a RA para mostrar cada manobra em 3D, de todos os ângulos."),
        processo([("01 · Pesquisa", "Desk research, formulário online com 15 respostas, mapa de empatia e benchmarking de 4 apps."), ("02 · Definição", "Personas, definição do problema, ideação, moodboard e arquitetura da informação."), ("03 · Protótipo", "Telas no Figma, nos modos claro e escuro, e manobras modeladas e animadas no Blender.")]),
        dados("O que a pesquisa mostrou", [("30%", "das mães e recém-nascidos não recebem os cuidados pós-natais necessários (OMS)."), ("65%", "das emergências pediátricas com recém-nascidos envolvem problemas respiratórios, como engasgo."), ("55%", "das mães relatam estresse, ansiedade ou depressão nas primeiras semanas após o parto (IBGE).")]),
        personas([("Laura Guimarães, 23", "Mãe de primeira viagem, estudante e analista de marketing. Concilia faculdade, trabalho e casa, e quer saber o que fazer numa emergência.", "LG"),
                  ("Rodrigo Leoni, 25", "Motoboy e pai solteiro de um menino de 3 anos, sem apoio familiar. Nunca usou apps na criação do filho, mas quer aprender a agir em emergências.", "RL")]),
        secao("A solução", duas("445f697d", "31bf6b55", "Telas do Bebê Seguro", "Telas do Bebê Seguro")
              + f'<h3 class="t-sub" style="margin-top:8px">O que o app oferece</h3><div class="grade-4">{fn}</div><p class="legenda-peq">Telas no modo escuro, pensado para quem abre o app de madrugada.</p>'),
        secao("Bastidores do 3D", f'<div class="midia-3d"><div class="img-box revela">{I("c3693ead", "Modelagem e animação do bebê no Blender")}</div><div class="img-box revela">{I("98d31f15", "Tela de RA com a técnica de RCP")}</div></div>'
              f'<div class="inclusao"><strong>Pensado para incluir:</strong>{inclusao}</div>',
              intro="Modelei e animei no Blender o bebê e a mão que demonstra cada gesto das manobras. Pelo prazo, a RA foi simulada como MVP: a animação foi exportada com fundo transparente e combinada no After Effects com a gravação de uma superfície real, como se a câmera tivesse encontrado o lugar onde o bebê aparece. Nos testes, os pais contaram que ver a manobra de vários ângulos explica mais do que um vídeo comum."),
        resultado("Resultado", "Testamos o protótipo com 7 mães e 4 pais. A chamada de emergência foi encontrada com facilidade, as dicas de cuidado emocional foram as mais elogiadas e a animação 3D ajudou a entender as manobras de vários ângulos. Os testes também apontaram ajustes para a próxima versão: deixar a busca de hospitais mais visível e trocar “Chat” por “Fórum” no menu, que por isso ainda aparece como “Chat” nas telas."),
        veja(["tokki", "mytholore"]),
    ]))

    # ================================================================ Tokki
    pecas = [("69ab6fd0", "Bolinha de gel"), ("1c7a92e5", "Slime"), ("4371c082", "Massinha"), ("f2d0bae5", "Farinha"), ("1350255f", "Pompom"), ("aa96b243", "Pedra de aquário"), ("57ad1b83", "Macarrão"), ("72abe2fb", "Feijão")]
    pc = "".join(f'<div class="peca revela"><div class="img">{I(h, "Peça sensorial: " + n)}</div><span>{n}</span></div>' for h, n in pecas)
    monstros = [("5cf41e37", "#c43e18", "Ansioso", "Forma espalhada e irregular, pelos para todo lado: o corpo transborda."),
                ("3008dc9d", "#007687", "Distante", "Forma compacta e fechada, com bolhas, como se estivesse submerso."),
                ("53e81538", "#966e00", "Feliz", "Forma arredondada que se expande e irradia energia, de forma leve."),
                ("ac9e031b", "#c82369", "Envergonhado", "Forma quadrada e rígida, com rachaduras: o corpo contraído."),
                ("c950de44", "#b21e1e", "Raivoso", "Forma estrelada e pontiaguda: a raiva que ocupa espaço antes de ter nome.")]
    mn = "".join(f'<div class="monstro revela"><div class="img">{I(h, "Monstrinho " + n)}</div><h4 style="color:{c}">{n}</h4><p>{d}</p></div>' for h, c, n, d in monstros)
    paginas["tokki"] = pagina("tokki", "Estudo de caso Tokki: brinquedo sensorial físico-digital que ajuda crianças a nomear o que sentem.", "\n".join([
        topo("Tokki", ["Produto", "Design de interação", "Pesquisa"], "Brinquedo sensorial físico-digital que ajuda crianças de 5 a 8 anos a identificar e nomear o que sentem, com um app que aproxima os pais."),
        capa("7d44574b", "O brinquedo Tokki com as peças sensoriais"),
        overview("O Tokki junta uma caixa com 3 slots, LEDs e botão, peças sensoriais com texturas diferentes e um app. A criança escolhe as peças que combinam com o que sente e encaixa no brinquedo. Na tela, um monstrinho traduz a emoção e sugere ações para se acalmar, além de perguntas para a conversa com os pais.",
                 [("MEU PAPEL", "Identidade visual, ideação do brinquedo, pesquisa e telas do app."), ("CONTEXTO", "Acadêmico · ODS 3 (Saúde e bem-estar)"), ("EQUIPE", "Grupo de 4 pessoas"), ("PALAVRAS-CHAVE", "Regulação emocional · Físico-digital · Infância")]),
        desafio("Crianças com dificuldade de perceber e nomear o que sentem, e pais que percebem o problema mas não sabem como agir. Buscar ajuda profissional ainda carrega estigma e é pouco acessível para famílias de baixa renda.",
                "Oferecer uma linguagem emocional que começa pelo corpo, com toque e textura, e depois chega às palavras, com os pais mediando a conversa."),
        processo([("01 · Pesquisa", "O problema, o que os pais vivem e referências como bexigas sensoriais, Toniebox e Kidzo."), ("02 · Definição", "Persona, jornada com fricções e oportunidades, e os pilares teóricos de Siegel e Ayres."), ("03 · Protótipo", "Circuito no Tinkercad, maquete com Arduino, design system e protótipo do app.")]),
        dados("O que a pesquisa mostrou", [("82,4%", "dos pais percebem a dificuldade emocional do filho, mas não sabem o que fazer depois."), ("Estigma", "Buscar ajuda profissional ainda trava muitas famílias, e as de baixa renda têm ainda menos acesso."), ("Mediação", "Quando os pais participam ativamente, a criança desenvolve a linguagem emocional com mais facilidade.")]),
        personas([("Valentina, 7", "Curiosa e sociável, mas não consegue nomear o que sente no meio de uma emoção intensa. Quer ser entendida sem ter que se explicar.", "5c4bb494")], cols=1),
        secao("A solução", duas("067844d0", "92b3c471", "O Tokki em uso", "O app do Tokki", "r20")),
        secao("Como funciona", passos_num([("#f25835", "#242423", 1, "Sentir", "A criança está agitada e não consegue explicar o que sente. Os pais tentam conversar."),
                                           ("#f2c53d", "#242423", 2, "Escolher", "Ela explora as peças e encaixa nos slots as três texturas que combinam com o que sente."),
                                           ("#f34987", "#242423", 3, "Entender", "O monstrinho aparece no app e traduz a emoção: “é isso mesmo que eu sentia?”"),
                                           ("#04c4d9", "#242423", 4, "Regular", "Ela segue a sugestão do app e usa as peças para se acalmar, com os pais por perto.")])
              + friccoes("Onde podia travar, e como o design responde", [("Muitas peças podem gerar indecisão.", "→ A criança escolhe só 3, e o LED confirma cada encaixe."), ("A espera pelo resultado gera impaciência.", "→ Luz e vibração no brinquedo e animação no app mostram que algo está acontecendo."), ("Os pais podem interpretar o resultado errado.", "→ O app mostra sinais da emoção e um relatório para os pais antes da conversa.")]),
              "lilas gap-40", intro="Da crise ao nome da emoção, em quatro passos."),
        secao("O brinquedo", f'<div class="grade-2"><div class="pilar revela"><strong>Papel das peças</strong><p>Integração Sensorial de Ayres: o sistema nervoso processa o que sente pelo corpo antes de processar cognitivamente.</p></div><div class="pilar revela"><strong>Papel dos monstrinhos</strong><p>“Name it to tame it” (Daniel Siegel): nomear uma emoção ativa o córtex pré-frontal e reduz a resposta da amígdala.</p></div></div>'
              f'<div style="display:flex;flex-direction:column;gap:16px"><h3 class="t-sub">As peças</h3><div class="pecas">{pc}</div></div>'
              f'<div style="display:flex;flex-direction:column;gap:16px"><h3 class="t-sub">Os monstrinhos</h3><p style="font-size:16px">Cada monstrinho traduz uma emoção em forma, textura e postura. A criança se reconhece antes de precisar nomear.</p><div class="monstros">{mn}</div></div>',
              "creme gap-40", intro="Uma caixa com 3 slots, LEDs e botão, um espaço para o celular e peças sensoriais. Cada peça é uma bexiga com um recheio diferente, para que a textura diga o que a criança ainda não consegue dizer."),
        secao("Identidade visual", f'<div class="duas-img"><div class="img-box r20 contain revela" style="background:#FFF9E9">{I("tokki-logo", "Logo do Tokki e variações")}</div><div class="img-box r20 revela">{I("5d2539fc", "Moodboard do Tokki")}</div></div>'
              + paleta("Cores vivas, mas deslocadas das primárias puras: sugerem emoção sem ditar qual.", [("Creme", "#fff9e9", "Base quente que não pressiona.", "#242423", "#eadebe"), ("Coral", "#f25835", "A intensidade do vermelho, sem agressividade.", "#242423", ""), ("Amarelo", "#f2c53d", "Luminosidade que comunica abertura.", "#242423", ""), ("Rosa", "#f34987", "A cor do cuidado e do afeto.", "#242423", ""), ("Turquesa", "#04c4d9", "O único frio: o outro lado da agitação.", "#242423", ""), ("Preto", "#242423", "Ancora o sistema e dá credibilidade.", "#fff9e9", "")])
              + fontes([('<span class="ab" style="font-family:Grandstander;font-weight:700;color:#242423">Ab</span>', "Grandstander", "DISPLAY E TÍTULOS", "Carrega a expressividade: é a voz do Tokki, da criança e da emoção.", "#fff9e9"),
                        ('<span class="ab" style="font-family:Cause;color:#242423">Ab</span>', "Cause", "CORPO DE TEXTO", "Serve o conteúdo e deixa a informação passar limpa, nas instruções e textos do app.", "#fff9e9")]),
              "gap-40", intro="Missão: ajudar crianças a identificar e nomear o que sentem, primeiro pelo corpo, depois pelas palavras. A estética busca ser lúdica sem infantilizar e expressiva sem ser caótica."),
        secao("Do circuito à maquete", f'<div class="grade-2"><div class="etapa-img revela"><div class="img-box">{I("d2df6ee5", "Componentes do circuito")}</div><span>Componentes do circuito</span></div><div class="etapa-img revela"><div class="img-box">{I("2a3a8ed0", "Maquete finalizada")}</div><span>Maquete finalizada</span></div></div>',
              "lilas", intro="O circuito foi montado no Tinkercad, testado com Arduino e levado para uma maquete em isopor e papelão: 3 slots com LEDs, botão e espaço para o celular."),
        secao("O aplicativo", f'<div style="display:flex;flex-direction:column;gap:16px"><p class="friccoes-titulo">Wireframes</p><div class="bloco-img revela" style="background:#f3eeff">{I("tokki-wireframes", "Wireframes do app Tokki")}</div></div>'
              f'<div style="display:flex;flex-direction:column;gap:16px"><p class="friccoes-titulo">Telas finais</p><div class="bloco-img revela" style="background:#e4d6fa">{I("tokki-telas-finais", "Telas finais do app Tokki")}</div></div>'
              '<div class="botoes">' + botao("Protótipo · cadastro", "https://www.figma.com/proto/mW7l8832oENVk97pfht37l/A3---Tokki--c%C3%B3pia-?node-id=1105-2505&starting-point-node-id=1105%3A2505")
              + botao("Protótipo · uso do brinquedo", "https://www.figma.com/proto/mW7l8832oENVk97pfht37l/A3---Tokki--c%C3%B3pia-?node-id=1142-4331&starting-point-node-id=1142%3A4331", "secundario") + "</div>",
              "gap-40", intro="O app tem duas camadas: a da criança, centrada no monstrinho e nas peças, e a dos pais, com histórico emocional e relatórios semanais."),
        resultado("Resultado e próximos passos", "Um brinquedo que transforma a crise em brincadeira: a criança sente, escolhe, entende e se regula. Os pais ganham um ponto de partida para a conversa, com histórico emocional e relatórios semanais no app.",
                  [("Onboarding", "Personalizar o resultado para cada criança desde o primeiro uso."), ("Sinais para os pais", "Mostrar sinais de cada emoção para os pais conferirem se o resultado faz sentido."), ("Ritual de uso", "Colocar o Tokki na rotina, para ele ser usado antes da conversa e não só na crise.")]),
        veja(["mytholore", "santara"]),
    ]), fontes_extra=True)

    # ================================================================ EcoPerto
    ajustes = [("Os ícones do mapa e do filtro eram difíceis de reconhecer.", "→ Ícones redesenhados, com mais destaque para o ecoponto no mapa."),
               ("O botão de check-in passava despercebido.", "→ Botão mais visível e uma tela que explica como o check-in funciona."),
               ("Na página do ecoponto, a parte verde parecia separada da branca.", "→ Página reorganizada para ler como um bloco só."),
               ("Catadores com menos escolaridade teriam dificuldade com tanto texto.", "→ Imagens ilustrativas, áudio nas telas e pesquisa por voz.")]
    aj = "".join(f'<div class="ajuste revela"><strong>{e(a)}</strong><p>{e(b)}</p></div>' for a, b in ajustes)
    comps = [("ecoperto-comp-estabelecimento", "Card de estabelecimento", "Mostra o local, a distância e os materiais aceitos, com o atalho para salvar."),
             ("ecoperto-comp-filtro", "Filtro e marcadores do mapa", "Filtro por material e os pinos de ecoponto com a distância, redesenhados depois do teste."),
             ("ecoperto-comp-missoes", "Missões e cupons", "A gamificação: missões coletivas do bairro e benefícios trocados por pontos."),
             ("ecoperto-comp-navegacao", "Navegação e check-in", "Barra de navegação do app e o botão de check-in, que ficou mais visível depois do teste.")]
    cp = "".join(f'<div class="componente revela"><div><strong>{t}</strong><p>{d}</p></div><img class="amostra-img" src="../assets/img/{h}.webp" alt="Componente: {t}" loading="lazy"></div>' for h, t, d in comps)
    solucao = [("71cfe5e3", "App do morador", "Mapa de ecopontos com filtro por material, check-in na máquina e pontos, ranking e missões do bairro."),
               ("e3f7f420", "App do catador", "Reserva de coleta no ecoponto (cancelada sozinha após 30 minutos de atraso), histórico de coletas e ganhos."),
               ("71cfe5e3", "Máquina de coleta", "Reconhece a pessoa por QR code ou código, mostra a capacidade e tem fluxos próprios para morador e catador."),
               ("dea22d2c", "Landing para empresas", "Convida empresas a adotar um bairro, com relatórios ESG, selo \"Empresa Amiga do Ecoperto\" e apoio com incentivos fiscais.")]
    sl = "".join(f'<div class="item-solucao revela"><div class="img-box">{I(h, t)}</div><strong>{t}</strong><p>{e(d)}</p></div>' for h, t, d in solucao)
    paginas["ecoperto"] = pagina("ecoperto", "Estudo de caso EcoPerto: plataforma de coleta seletiva nas periferias, com dois apps, máquina de coleta e landing para empresas.", "\n".join([
        topo("EcoPerto", ["UX/UI", "Pesquisa", "Design system"], "Plataforma que conecta moradores, catadores, comércios e empresas para facilitar a coleta seletiva nas periferias."),
        capa("71cfe5e3", "App e máquina de coleta do EcoPerto"),
        overview("O EcoPerto aproxima quem descarta de quem recicla. Moradores encontram pontos de coleta perto de casa, catadores ganham renda e visibilidade, e empresas podem adotar um bairro, financiando a estrutura de coleta e fortalecendo sua atuação ESG. O projeto tem dois apps (moradores e catadores), a interface da máquina de coleta e uma landing page para empresas.",
                 [("MEU PAPEL", "Pesquisa, design system e wireframes. As telas finais foram feitas pela equipe."), ("CONTEXTO", "Acadêmico · 2º semestre de 2025"), ("EQUIPE", "Trabalho em grupo"), ("PALAVRAS-CHAVE", "Coleta seletiva · Periferias · ESG")]),
        desafio("Nas periferias, a coleta seletiva quase não chega: faltam pontos de descarte e informação, e os catadores trabalham sem reconhecimento nem renda estável.",
                "Criar uma rede que facilite o descarte correto no bairro, valorize o trabalho dos catadores e dê às empresas um jeito concreto de investir em impacto local."),
        processo([("01 · Pesquisa", "Coleta seletiva nas periferias e a rotina de moradores, catadores e comércios."), ("02 · Design system", "Cores, tipografia, tokens e componentes compartilhados pelos apps, pela máquina e pela landing."), ("03 · Wireframes", "Arquitetura de informação, wireframes e fluxos dos dois apps, levados pela equipe para a alta fidelidade."), ("04 · Teste e iteração", "Teste com usuários e ajustes nos ícones, no check-in e na acessibilidade.")], cols=4,
                 extra=f'<div class="bloco-img revela" style="background:#294733;display:flex;justify-content:center;padding:24px">{I("e28ded72", "Wireframes do EcoPerto")}</div>'),
        secao("O que mudou depois do teste",
              '<div class="grade-2"><div class="tarefa revela"><strong>Tarefas · morador</strong><ol><li>Encontrar um ecoponto que aceite metal e salvar</li><li>Encontrar um ecoponto a até 5 km usando os filtros</li><li>Descobrir como fazer check-in e entregar a coleta</li><li>Encontrar as missões semanais do bairro</li></ol></div>'
              '<div class="tarefa revela"><strong>Tarefas · catador</strong><ol><li>Encontrar um ponto de coleta disponível e reservar</li><li>Encontrar a rota até um ecoponto</li><li>Descobrir como fazer check-in e entregar a coleta</li></ol></div></div>'
              f'<p class="friccoes-titulo">O que travou, e como o design respondeu</p><div class="grade-4">{aj}</div>',
              "lilas", intro="Testamos o protótipo com tarefas para os dois perfis e ajustamos os pontos onde a navegação travou."),
        secao("Design system",
              paleta("Cinco cores base. No arquivo, cada uma tem escala completa de 50 a 900.", [("Verde", "#294733", "Primária: a base da marca, ligada à natureza.", "#fbfce3", ""), ("Creme", "#fbfce3", "Secundária: fundo mais acolhedor que o branco.", "#294733", "#d4d8d4"), ("Oliva", "#b8b77c", "Sucesso: confirmações e conquistas.", "#294733", ""), ("Terra", "#783d1a", "Alerta: um tom que lembra papelão.", "#fbfce3", ""), ("Rosa", "#eda6d8", "Destaques e erros, sem agressividade.", "#294733", "")])
              + fontes([('<span class="ab" style="font-family:Montserrat;font-weight:800;color:#294733">Ab</span>', "Roca One", "TÍTULOS", "Arredondada e com personalidade: dá o tom amigável da marca.", "#fbfce3"),
                        ('<span class="ab" style="font-family:Montserrat;color:#294733">Ab</span>', "Montserrat", "SUBTÍTULOS, TEXTO E INTERFACE", "Legível tanto na tela pequena do celular quanto na tela grande da máquina.", "#fbfce3")])
              + f'<div style="display:flex;flex-direction:column;gap:16px"><h3 class="t-sub">Componentes</h3><p style="font-size:16px">Alguns dos componentes próprios do EcoPerto, direto da biblioteca.</p><div class="grade-2">{cp}</div></div>',
              "gap-40", intro="Um único sistema para os dois apps, a máquina e a landing: verde-escuro de base, creme acolhedor e tons de terra. Tem tokens de cor, raio e espaçamento com modo claro e escuro, sombras por cor e uma biblioteca de componentes, dos básicos (botões, inputs, chips, alertas) aos próprios do EcoPerto, como card de estabelecimento, filtro de material e botão de check-in."),
        secao("A solução", f'<div class="grade-2" style="row-gap:40px">{sl}</div>', intro="Quatro peças que conversam entre si: o morador descarta, o catador coleta, a máquina registra e as empresas financiam."),
        resultado("Resultado", "Entregamos dois apps, a interface da máquina e uma landing para empresas, todos sobre o mesmo design system. O teste com usuários guiou os ajustes finais, com atenção especial à acessibilidade para os catadores."),
        veja(["bebe-seguro", "tokki"]),
    ]), fontes_extra=True)

    # ================================================================ MythoLore
    mitos = [("de90de3d", "#598c76", "#ffffff", "#d9bc73", "Odisseu", "O Herói que Desafiou os Deuses", "Há muito tempo, existia um rei chamado Odisseu, que governava a pequena e acolhedora ilha de Ítaca."),
             ("aa5984d4", "#d9bc73", "#2f2f2f", "#588c75", "Rei Midas", "O Preço do Desejo", "No reino da Frígia vivia o rei Midas, um homem conhecido por sua hospitalidade."),
             ("cc662e17", "#a8b57d", "#2f2f2f", "#588c75", "Perseu e Medusa", "Quando o Destino Chama", "Perseu nasceu de um amor proibido entre Zeus e Dánae, trancada pelo próprio pai, Acrísio.")]
    mt = "".join(f'<div class="mito revela" style="background:{bg};color:{tx}"><div class="ilu">{I(h, "Ilustração do mito " + n)}</div><div class="txt"><b>{n}</b><i>{t}</i><span>{d}</span><div class="barra"><i style="background:{bar}"></i></div></div></div>' for h, bg, tx, bar, n, t, d in mitos)
    respostas = [("A)  Sua força física inigualável em combate", False), ("B)  Sua riqueza e frota de navios poderosa", False), ("C)  Sua inteligência e habilidade em encontrar soluções", True), ("D)  Sua profunda devoção a todos os deuses do Olimpo", False)]
    rs = "".join(f'<button type="button" class="resposta"{" data-certa" if c else ""}>{e(t)}</button>' for t, c in respostas)
    paginas["mytholore"] = pagina("mytholore", "Estudo de caso MythoLore: plataforma web de storytelling interativo com mitos gregos e quiz, para escolas.", "\n".join([
        topo("MythoLore", ["UX/UI", "Web", "Storytelling"], "Plataforma web de storytelling interativo que transforma mitos gregos em histórias ilustradas, com um quiz no final."),
        capa("f23533bd", "A plataforma MythoLore num tablet"),
        overview("No MythoLore, cada mito é dividido em telas curtas, com uma ilustração em estilo HQ ao lado do texto e uma barra de progresso. Cada história tem uma cor própria: Odisseu em verde, Rei Midas em dourado, Perseu em verde-sálvia. No fim, um quiz testa o que a pessoa aprendeu. O foco são escolas e professores, mas as histórias são para qualquer pessoa curiosa pelo mundo antigo. As ilustrações foram geradas com IA.",
                 [("MEU PAPEL", "Pesquisas, telas e identidade visual."), ("CONTEXTO", "Acadêmico · A3 Estudos críticos"), ("EQUIPE", "Grupo de 3 pessoas"), ("PALAVRAS-CHAVE", "Storytelling · Educação · Mitologia")]),
        desafio("Estudar mitologia grega na escola costuma ser cansativo: textos longos, pouca imagem e pouco engajamento dos alunos.",
                "Transformar os mitos numa experiência visual, dividida em partes curtas, que prenda a atenção do aluno e facilite o trabalho do professor."),
        processo([("01 · Pesquisa", "Como a mitologia grega é ensinada e referências de sites editoriais e ilustrados, como galerias em carrossel e guias com uma cor por história."), ("02 · Definição", "Identidade visual (logo, paleta e tipografia), arquitetura das telas e wireframes em baixa fidelidade."), ("03 · Protótipo", "Telas da biblioteca, das histórias e do quiz, com componentes para cards, respostas e navegação.")]),
        secao("Identidade visual", f'<div class="duas-img"><div class="img-box r20 contain revela" style="background:#070707">{I("mytholore-logo", "Logo do MythoLore")}</div><div class="img-box r20 revela">{I("2c18e5ba", "Referências visuais do MythoLore")}</div></div>'
              + paleta("Fundo preto para a leitura e uma cor por mito, tirada da própria ilustração. O dourado também marca o progresso e o verde marca a resposta certa no quiz.",
                       [("Preto", "#070707", "Fundo da biblioteca e do quiz: a sala escura onde as histórias acendem.", "#ffffff", ""), ("Verde Odisseu", "#598c76", "O mar da Odisseia. Também marca a resposta certa.", "#ffffff", ""), ("Dourado Midas", "#d9bc73", "O ouro do Rei Midas e a cor da barra de progresso.", "#1c0b33", ""), ("Sálvia Perseu", "#a8b57d", "O verde de pedra da caverna das Górgonas.", "#1c0b33", ""), ("Grafite", "#393939", "Cartões e respostas do quiz, sobre o preto.", "#ffffff", ""), ("Branco", "#ffffff", "Texto sobre o preto e sobre o verde.", "#1c0b33", "#e2daf0")])
              + fontes([('<span class="ab" style="font-family:Literata;font-weight:600;font-style:italic;color:#070707">Ab</span>', "Literata · SemiBold Italic", "TÍTULOS DOS MITOS", "Dá o tom de livro antigo e de narração: é a voz de quem conta a história.", "#f4f1ea"),
                        ('<span class="ab" style="font-family:Literata;color:#070707">Ab</span>', "Literata · Regular", "TEXTO DAS HISTÓRIAS E DO QUIZ", "A mesma família no corpo de texto deixa a leitura confortável nas telas longas.", "#f4f1ea")]),
              "gap-40", intro="Um portal escuro para histórias antigas: fundo preto, como uma sala de leitura, para a ilustração e a cor de cada mito aparecerem. O logo usa letras de traço reto, inspiradas na escrita grega entalhada."),
        secao("Dos wireframes às telas", f'<div style="display:flex;flex-direction:column;gap:16px"><p class="friccoes-titulo">Wireframes</p><div class="bloco-img revela" style="background:#f0f0f0">{I("mytholore-wireframes", "Wireframes do MythoLore")}</div></div>'
              f'<div style="display:flex;flex-direction:column;gap:16px"><p class="friccoes-titulo">Telas finais</p><div class="bloco-img revela" style="background:#070707">{I("mytholore-telas-finais", "Telas finais do MythoLore")}</div></div>'
              f'<div style="display:flex;flex-direction:column;gap:16px"><p class="friccoes-titulo">Um mito, uma cor</p><div class="grade-3">{mt}</div></div>'
              '<div class="botoes">' + botao("Ver protótipo navegável", "https://www.figma.com/proto/uY3Hr8UuO0RRLMElO6nbvN/A3-estudos-cr%C3%ADticos--c%C3%B3pia-?node-id=24-56&starting-point-node-id=24%3A56") + "</div>",
              "gap-40", intro="Comecei pela estrutura em cinza, com a home em carrossel curvo e a tela do mito dividida entre ilustração e texto. Na alta fidelidade, entraram o fundo preto, a Literata e a cor de cada mito."),
        secao("A jornada", passos_num([("#070707", "#ffffff", 1, "Escolher", "Na home, a pessoa busca um mito ou passeia pelo carrossel curvo de capas ilustradas."),
                                       ("#598c76", "#ffffff", 2, "Ler", "A história é dividida em telas curtas: ilustração à esquerda, texto à direita e uma barra de progresso."),
                                       ("#d9bc73", "#1c0b33", 3, "Testar", "No fim do mito, um convite para o quiz. Dá para dizer \"agora não\" e seguir explorando."),
                                       ("#a8b57d", "#1c0b33", 4, "Continuar", "A pontuação aparece com uma mensagem sobre o mito, e outros mitos são sugeridos para ler depois.")])
              + friccoes("Decisões de design", [("Textos longos cansam o leitor.", "→ Cada mito vira telas curtas, e a barra de progresso mostra quanto falta."), ("Todas as histórias pareciam iguais.", "→ Cada mito ganhou a cor da sua ilustração, do fundo do texto aos detalhes."), ("O quiz pode virar prova e afastar.", "→ Ele é opcional, tem dois níveis e termina sugerindo novos mitos, não só a nota.")]),
              "lilas gap-40", intro="Da escolha do mito ao resultado do quiz, em quatro passos."),
        secao("O quiz", f'<div class="quiz"><div style="display:flex;flex-direction:column;gap:12px"><div class="quiz-tela revela"><p class="q">Questão 1</p><h3>Qual era a principal característica pela qual Odisseu, rei de Ítaca, era conhecido?</h3>{rs}<div class="barra"><i></i></div><p class="quiz-feedback" aria-live="polite"></p></div><p class="friccoes-titulo">Experimente: passe o mouse nas respostas e clique na certa.</p></div>'
              '<div class="quiz-lado"><div class="friccao revela"><strong>Dois níveis por mito</strong><p>Um quiz de 6 a 7 perguntas e uma versão "+ difícil", com detalhes que só quem leu com atenção acerta.</p></div><div class="friccao revela"><strong>Respostas como componente</strong><p>Padrão, hover e correta: a resposta certa acende no verde do Odisseu.</p></div><div class="friccao revela"><strong>Pontuação que convida a continuar</strong><p>A tela final mostra a nota, uma mensagem sobre o mito e outros mitos para explorar.</p></div></div></div>',
              intro="Fecha o ciclo de aprendizado sem virar prova. As perguntas saem do próprio texto do mito, e as respostas são componentes com três estados."),
        secao("A solução", duas("3cd8fa83", "7aded56f", "Telas do MythoLore", "Telas do MythoLore")),
        resultado("Resultado e próximos passos", "Uma biblioteca de mitos que se lê como uma HQ: telas curtas, ilustração em destaque, uma cor para cada história e um quiz que fecha o ciclo sem virar prova. Três mitos completos no protótipo: Odisseu, Rei Midas e Perseu e Medusa.",
                  [("Mais mitos", "Ampliar a biblioteca e organizar os mitos por tema, como heróis, deuses e criaturas."), ("Versão para celular", "Adaptar a tela dividida para o celular, onde a maioria dos alunos lê."), ("Teste com a sala de aula", "Testar com alunos e professores para medir se a leitura e o quiz ajudam de verdade.")]),
        veja(["santara", "maracatu"]),
    ]), fontes_extra=True)

    # ================================================================ Santara
    paginas["santara"] = pagina("santara", "Estudo de caso Santara: identidade visual e e-commerce para uma loja de roupas indianas com raiz nordestina.", "\n".join([
        topo("Santara", ["Branding", "Identidade visual", "Site"], "Identidade visual e e-commerce para uma loja de roupas indianas, unindo a cultura indiana e a nordestina."),
        capa("1ac22f1e", "Fachada da loja Santara"),
        overview("A Santara é uma loja de roupas indianas elegante, delicada e criativa. O nome significa \"flor de tangerina\", e foi o ponto de partida do logo, que reúne a flor de lótus, a mandala e a tangerina, com uma tipografia que lembra a xilogravura nordestina.",
                 [("MEU PAPEL", "Projeto completo, feito por mim: pesquisa, conceito, identidade, aplicações e site."), ("CONTEXTO", "Freelance · 2024"), ("EQUIPE", "Individual"), ("PALAVRAS-CHAVE", "Branding · Moda · E-commerce")]),
        desafio("Atualizar a marca para um posicionamento mais elegante e profissional, que passe credibilidade e se diferencie dos concorrentes.",
                "Criar uma identidade única e moderna que traduza a personalidade da marca, com confiança, exclusividade e delicadeza, de forma sutil."),
        processo([("01 · Pesquisa", "Briefing, público e concorrentes, e a síntese das palavras que definem a marca."), ("02 · Definição", "Painel semântico e o conceito do nome, flor de tangerina, como base do símbolo."), ("03 · Aplicações", "Logo, paleta, tipografia e grafismos aplicados na fachada, nas embalagens, nas redes e no site.")]),
        dados("O DNA da marca", [("Elegante", "O centro da personalidade: sofisticada sem exagero, do jeito que a cliente quer se sentir."), ("Delicada", "Traço fino, cores suaves e detalhes sutis no lugar de tons vibrantes."), ("Criativa", "Duas culturas ricas numa marca só: a indiana e a nordestina.")]),
        secao("Identidade visual", f'<div class="duas-img"><div class="img-box r20 contain revela" style="background:#f2f0e4">{I("santara-logo", "Logo da Santara")}</div><div class="img-box r20 contain revela" style="background:#f2f0e4">{I("santara-construcao", "Construção do logo da Santara")}</div></div>'
              + paleta("Tons terrosos que conversam com a cultura nordestina, com o laranja e o verde lembrando a tangerina. Sem cores muito vibrantes, a paleta combina com a moda e passa elegância. O logo só aparece em laranja ou bege.",
                       [("Laranja", "#b85d42", "A cor do logo, tirada da tangerina do nome.", "#ffffff", ""), ("Bege", "#eedaca", "Fundo claro e a versão clara do logo.", "#1c0b33", ""), ("Marrom", "#a77851", "Tom terroso que puxa a raiz nordestina.", "#ffffff", ""), ("Bege escuro", "#d4b8a0", "Apoio em texturas, etiquetas e fundos.", "#1c0b33", ""), ("Verde", "#173224", "O verde escuro da fachada: traz elegância.", "#ffffff", ""), ("Verde claro", "#4d685c", "Ícones, linhas e detalhes de apoio.", "#ffffff", "")])
              + fontes([('<span class="ab" style="font-family:Neuton;color:#b85d42">Ab</span>', "Neuton · Regular", "TÍTULOS", "Serifada e elegante: dá o tom sofisticado da marca nos títulos.", "#f2f0e4"),
                        ('<img class="ab" src="../assets/img/santara-author.webp" alt="" style="width:112px;height:auto" loading="lazy">', "Author · Regular", "TEXTOS", "Moderna e sutil: equilibra a serifa nos textos corridos, no site e nas etiquetas.", "#f2f0e4")]),
              "gap-40", intro="O símbolo nasce do nome: Santara significa flor de tangerina. A flor de lótus e a mandala trazem a cultura indiana, e as letras estilizadas lembram a xilogravura nordestina."),
        secao("Elementos visuais", f'<div class="tres-img"><div class="img-box branco revela">{I("f847d7ec", "Grafismos da Santara")}</div><div class="img-box branco revela">{I("471aeb04", "Ícones da Santara")}</div><div class="img-box revela">{I("ad90d1a7", "Textura da Santara")}</div></div>',
              intro="Grafismos inspirados em mandalas, estrelas e na lua, ícones próprios para o site e as redes, e uma textura que repete os elementos nas embalagens e nos fundos."),
        secao("Aplicações", duas("c2d74e21", "49c0dac9", "Aplicação da marca Santara", "Aplicação da marca Santara")
              + tres([("be7c9840", "Caixa de entrega"), ("e7c8a74f", "Camisa"), ("251a2aed", "Sacola")])
              + tres([("1c02a0fa", "Agenda"), ("6236ec5c", "Adesivos e etiqueta"), ("b167815b", "Cartão de visitas")]),
              intro="Da fachada à caixa de entrega: a marca aplicada no Instagram, na ecobag, na camisa, na sacola, nos adesivos e etiquetas, no cartão de visitas e na agenda."),
        secao("O site", larga("288d5f53", "Site da Santara num notebook") + '<div class="botoes">' + botao("Ver o site completo", "https://www.figma.com/proto/kMoPfewNtLINSb1MlFclgl/Santara?node-id=142-2309&starting-point-node-id=142%3A2309&scaling=scale-down-width") + "</div>",
              intro="Um e-commerce com a cara da marca: banner de coleção, vitrine de vestidos novos, bazar e um banner de frete grátis com a textura. Ícones próprios explicam pagamento, suporte e trocas."),
        resultado("Resultado", "Uma identidade completa e com raiz: do símbolo à fachada, das embalagens ao e-commerce, tudo nasce da flor de tangerina e da mistura entre a cultura indiana e a nordestina. A marca ganhou também um manual próprio, para manter a comunicação coerente."),
        veja(["maracatu", "ecoperto"]),
    ]), fontes_extra=True)

    # ================================================================ Maracatu
    paginas["maracatu"] = pagina("maracatu", "Estudo de caso Maracatu: marca e landing page de cachaças com sabores amazônicos e lendas brasileiras.", "\n".join([
        topo("Maracatu", ["Branding", "Landing page", "Ilustração"], "Marca e landing page para a Maracatu, \"a bebida das lendas\": cachaças com sabores amazônicos."),
        capa("68b0ad84", "Garrafas da Maracatu"),
        overview("Cada sabor da Maracatu carrega uma lenda brasileira: a Caipora no jambu, a Cuca no açaí e a Vitória-régia no cupuaçu. A identidade vai do rótulo à embalagem, aos porta-copos, ao merchan e ao stand de festival, e a landing page convida a pessoa a descobrir qual lenda combina com ela.",
                 [("MEU PAPEL", "Pesquisas, ilustrações e aplicações da marca."), ("CONTEXTO", "Acadêmico"), ("EQUIPE", "Grupo de 6 pessoas"), ("PALAVRAS-CHAVE", "Branding · Bebidas · Cultura brasileira")]),
        desafio("Apresentar a cachaça como uma bebida leve, jovem e para compartilhar, sem perder a ligação com a cultura e as lendas brasileiras.",
                "Criar uma marca com personalidade em cada sabor e uma landing que convide a pessoa a descobrir qual sabor combina com ela."),
        processo([("01 · Pesquisa", "Lendas brasileiras, sabores amazônicos e o público de festivais."), ("02 · Definição", "A personalidade de cada sabor e as ilustrações das lendas nos rótulos."), ("03 · Protótipo", "Rótulos, embalagem, porta-copos, merchan, stand de festival e landing page.")]),
        secao("As lendas", larga("59f375b3", "Ilustrações da Caipora, da Cuca e da Vitória-régia"),
              intro="Caipora, Cuca e Vitória-régia: três lendas, três sabores. Ilustrei as personagens para os rótulos, e elas se repetem em todas as aplicações da marca."),
        secao("Embalagem e aplicações", duas("10fcf588", "acd98992", "Rótulo e embalagem da Maracatu", "Porta-copos da Maracatu") + duas("77c2ebaa", "220958db", "Aplicação da marca Maracatu", "Aplicação da marca Maracatu"),
              intro="Do rótulo ao stand: a embalagem de seis garrafas, os porta-copos que contam cada lenda, os copos, o merchan e o quiosque para festivais."),
        secao("O site", larga("ff545f64", "Landing page da Maracatu") + '<div class="botoes">' + botao("Ver protótipo navegável", "https://www.figma.com/proto/ewbPyCtehZRnt0mCAl1Okx/Maracatu-Prot%C3%B3tipo---Landing-Page?page-id=0%3A1&node-id=0-4271") + "</div>",
              intro="Uma landing page em que cada lenda vira uma carta: a pessoa escolhe uma e descobre qual Maracatu combina com ela."),
        resultado("Resultado", "Uma marca festiva e brasileira, pensada para festivais: três lendas ilustradas que viram sabores, rótulos, porta-copos, merchan, um stand e um site navegável que conta as histórias."),
        veja(["ecoperto", "bebe-seguro"]),
    ]))

    return paginas
