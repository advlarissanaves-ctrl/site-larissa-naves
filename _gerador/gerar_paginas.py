# -*- coding: utf-8 -*-
"""Gera as páginas internas do site no visual novo (identidade 2026-12).

Uso:  python _gerador/gerar_paginas.py
Cada página mantém o mesmo endereço (.html) do site antigo, para não perder o Google.
A página inicial (index.html) é editada à mão e não é gerada aqui.
"""
import html
import os
from urllib.parse import quote

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://larissanavesadvocacia.com.br/"
WA = "https://wa.me/5591986359017"
V_CSS = "20261217"
V_JS = "20261202"
V_AN = "20261206"

SVG_WA = ('<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.1l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.2-.4.3-.4.8-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.9 11.9 0 0 0 4.6 4c1.7.7 2.3.8 3.2.6.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.2-1.2-.1-.1-.3-.2-.5-.3z"/></svg>')

MSG_PADRAO = "Olá, vim pelo site e gostaria de agendar uma consulta estratégica."


def wa(msg=MSG_PADRAO):
    return WA + "?text=" + quote(msg, safe="")


def e(t):
    return html.escape(t, quote=True)


JSONLD = ('{"@context": "https://schema.org", "@type": "LegalService", "name": "Larissa Naves Advocacia", '
          '"url": "https://larissanavesadvocacia.com.br/", "image": "https://larissanavesadvocacia.com.br/assets/ln/img/og-logo.jpg", '
          '"telephone": "+55-91-98635-9017", "email": "adv.larissanaves@gmail.com", '
          '"description": "Escritório de advocacia em Direito de Família e Sucessões em Belém - PA e atendimento online para todo o Brasil: divórcio, guarda, pensão alimentícia, inventário e planejamento patrimonial.", '
          '"address": {"@type": "PostalAddress", "addressLocality": "Belém", "addressRegion": "PA", "addressCountry": "BR"}, '
          '"areaServed": ["Belém", "Pará", "Brasil"], '
          '"sameAs": ["https://www.instagram.com/adv_larissanaves", "https://www.facebook.com/profile.php?id=61578991993417"]}')


# ---------------------------------------------------------------- moldura

def cabeca(p, b):
    """p = dados da página; b = prefixo dos caminhos ('' ou '/')."""
    url = SITE + p["arquivo"]
    extra = p.get("jsonld_extra", "")
    robots = '<meta name="robots" content="noindex">\n' if p.get("noindex") else ""
    return f'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(p["title"])}</title>
<meta name="description" content="{e(p["desc"])}">
{robots}<link rel="canonical" href="{url}">
<meta property="og:type" content="{p.get("og_type", "website")}">
<meta property="og:site_name" content="Larissa Naves Advocacia">
<meta property="og:locale" content="pt_BR">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{e(p.get("og_title", p["title"]))}">
<meta property="og:description" content="{e(p["desc"])}">
<meta property="og:image" content="{SITE}{p.get("og_image", "assets/ln/img/og-logo.jpg")}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#2E1D17">
<link rel="icon" type="image/png" sizes="48x48" href="{b}assets/ln/img/favicon-48.png">
<link rel="apple-touch-icon" href="{b}assets/ln/img/favicon-180.png">
<link rel="preload" href="{b}assets/ln/fonts/CormorantGaramond.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{b}assets/ln/fonts/Poppins-Light.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{b}assets/ln/site.css?v={V_CSS}">
<script src="{b}js/analytics.js?v={V_AN}"></script>
<script type="application/ld+json">
{JSONLD}
</script>{extra}
</head>
<body>
<a class="skip" href="#conteudo">Ir para o conteúdo</a>
'''


AREAS_MENU = [
    ("reconhecimentouniaoestavel.html", "União Estável"),
    ("planejamentopatrimonial.html", "Planejamento Patrimonial"),
    ("guardadefilhos.html", "Guarda de Filhos"),
    ("pensaoalimenticia.html", "Pensão Alimentícia"),
    ("regulamentacaovisitas.html", "Regulamentação de Visitas"),
    ("investigacaopaternidade.html", "Investigação de Paternidade"),
]


def topo(atual, b, msg):
    def a(href, txt):
        cur = ' aria-current="page"' if href == atual else ""
        return f'<a href="{b}{href}"{cur}>{txt}</a>'
    sub = "\n          ".join(a(h, t) for h, t in AREAS_MENU)
    inicio = f'<a href="{b or ""}{"index.html" if not b else ""}">Início</a>' if b else '<a href="index.html">Início</a>'
    return f'''
<header class="topo">
  <div class="wrap">
    <a class="marca" href="{b}index.html" aria-label="Larissa Naves Advocacia Estratégica — página inicial">
      <img src="{b}assets/ln/img/logo-premium-horizontal.png" alt="Larissa Naves · Advocacia Estratégica" width="309" height="66">
    </a>
    <button class="hamb" aria-label="Abrir menu" aria-expanded="false" aria-controls="menu"><span></span><span></span><span></span></button>
    <nav class="menu" id="menu" aria-label="Menu principal">
      {a("pactoantenupcial.html", "Pacto")}
      {a("divorcio.html", "Divórcio")}
      {a("inventario.html", "Inventário")}
      <div class="sub">
        <button aria-expanded="false">Áreas ▾</button>
        <div class="sub-lista">
          {sub}
        </div>
      </div>
      <a href="{b}index.html#ferramentas">Ferramentas</a>
      {a("blog.html", "Blog")}
      <a class="btn btn-primario" href="{wa(msg)}" target="_blank" rel="noopener">Consulta estratégica</a>
    </nav>
  </div>
</header>

<main id="conteudo">
'''


def rodape(b, msg):
    return f'''
</main>

<footer class="rodape">
  <div class="wrap">
    <div class="grade">
      <div>
        <img class="logo" src="{b}assets/ln/img/logo-premium-vertical.png" alt="Larissa Naves · Advocacia Estratégica" width="235" height="128" loading="lazy">
        <p>Advocacia de Família e Sucessões.<br>Dra. Larissa Naves · OAB/PA 36.540</p>
      </div>
      <div>
        <h4>Contato</h4>
        <ul>
          <li><a href="{WA}" target="_blank" rel="noopener">WhatsApp (91) 98635-9017</a></li>
          <li><a href="mailto:adv.larissanaves@gmail.com">adv.larissanaves@gmail.com</a></li>
          <li>Belém/PA</li>
          <li><a href="{b}agende.html">Como agendar a consulta</a></li>
        </ul>
      </div>
      <div>
        <h4>Áreas</h4>
        <ul>
          <li><a href="{b}pactoantenupcial.html">Pacto Antenupcial</a></li>
          <li><a href="{b}divorcio.html">Divórcio e Partilha</a></li>
          <li><a href="{b}inventario.html">Inventário</a></li>
          <li><a href="{b}planejamentopatrimonial.html">Planejamento Patrimonial</a></li>
          <li><a href="{b}guardadefilhos.html">Guarda de Filhos</a></li>
        </ul>
      </div>
      <div>
        <h4>Acompanhe</h4>
        <ul>
          <li><a href="https://www.instagram.com/adv_larissanaves" target="_blank" rel="noopener">Instagram</a></li>
          <li><a href="https://www.facebook.com/profile.php?id=61578991993417" target="_blank" rel="noopener">Facebook</a></li>
          <li><a href="{b}blog.html">Blog</a></li>
          <li><a href="{b}ferramentas/">Ferramentas gratuitas</a></li>
        </ul>
      </div>
    </div>
  </div>
  <div class="wrap base">
    <span>© <span id="ano">2026</span> Larissa Naves Advocacia. Todos os direitos reservados.</span>
    <span><a href="{b}privacidade.html">Política de privacidade</a> · Conteúdo informativo, que não substitui a consulta com advogada.</span>
  </div>
</footer>

<a class="whatsapp-float" href="{wa(msg)}" target="_blank" rel="noopener" aria-label="Agendar pelo WhatsApp">
  {SVG_WA}
  <span>Agende pelo WhatsApp</span>
</a>

<script src="{b}assets/ln/site.js?v={V_JS}" defer></script>
</body>
</html>
'''


# ---------------------------------------------------------------- privacidade

def pagina_privacidade():
    p = dict(arquivo="privacidade.html",
             title="Política de Privacidade | Larissa Naves Advocacia",
             desc="Como o site da Larissa Naves Advocacia trata os dados de quem visita as páginas, usa as ferramentas ou entra em contato pelo WhatsApp.")
    corpo = bloco_topo("Privacidade", "Política de <em>privacidade</em>",
                       "Como este site trata os seus dados, em linguagem simples.",
                       MSG_PADRAO, botao=None, trilha=[("index.html", "Início"), (None, "Política de privacidade")])
    corpo += f'''
<section class="secao">
  <div class="wrap">
    <article class="texto artigo">
      <p class="autor">Atualizada em 15 de dezembro de 2026</p>
      <p>Esta política explica quais dados são tratados quando você visita o site larissanavesadvocacia.com.br, usa as ferramentas gratuitas ou entra em contato com o escritório, e como você pode exercer os seus direitos previstos na Lei Geral de Proteção de Dados Pessoais (Lei nº 13.709/2018).</p>

      <h2>1. Quem é responsável pelos seus dados</h2>
      <p>Larissa Naves Advocacia, escritório da advogada Larissa Naves (OAB/PA 36.540), com sede em Belém/PA. Contato para assuntos de privacidade: <a href="mailto:adv.larissanaves@gmail.com">adv.larissanaves@gmail.com</a> ou WhatsApp (91) 98635-9017.</p>

      <h2>2. Quais dados são tratados</h2>
      <ul>
        <li><strong>Navegação e anúncios:</strong> o site usa o Google Tag Manager, o Google Analytics, a tag do Google Ads e o Pixel da Meta (Facebook e Instagram). Essas ferramentas usam cookies e identificadores para registrar páginas visitadas, cliques nos botões de contato, tipo de aparelho e navegador, endereço IP e a origem da visita (por exemplo, o anúncio ou a campanha que trouxe você ao site).</li>
        <li><strong>Estatística de acesso:</strong> uma ferramenta de estatística sem cookies registra a página visitada, a página de origem e os cliques, sem identificar você pelo nome.</li>
        <li><strong>Teste de violência patrimonial:</strong> por se tratar de assunto delicado, a página do teste não carrega nenhuma das ferramentas de medição e de anúncios citadas acima. As respostas ficam só no seu navegador e não são enviadas ao escritório. Se você clicar para falar pelo WhatsApp, a mensagem sugerida menciona o teste, e você pode apagá-la ou mudá-la antes de enviar.</li>
        <li><strong>Ferramentas gratuitas:</strong> as calculadoras, simuladores e checklists funcionam no seu próprio navegador. As respostas e os valores que você digita não são enviados nem guardados pelo escritório.</li>
        <li><strong>Contato pelo WhatsApp:</strong> ao clicar nos botões de contato, você é levado ao WhatsApp. O que você enviar ao escritório (nome, telefone, relato do caso, documentos) é recebido pelo escritório e registrado no sistema interno de atendimento.</li>
        <li><strong>Prévia do Instagram:</strong> as últimas postagens exibidas na página inicial são carregadas pelo serviço Behold a partir do Instagram, que podem receber dados técnicos da sua visita, como o endereço IP.</li>
      </ul>

      <h2>3. Para que os dados são usados</h2>
      <ul>
        <li>responder ao seu contato, organizar o atendimento e agendar a consulta;</li>
        <li>prestar os serviços jurídicos contratados;</li>
        <li>medir o alcance dos anúncios e entender quais páginas são mais úteis, para melhorar o site.</li>
      </ul>
      <p>O escritório não vende dados pessoais.</p>

      <h2>4. Fundamento para o tratamento</h2>
      <p>Os dados são tratados nas hipóteses previstas na LGPD, como os procedimentos preliminares relacionados a um contrato a pedido de quem procura o escritório, o cumprimento de obrigações legais e profissionais, o exercício regular de direitos e o legítimo interesse do escritório em medir e melhorar o site e os anúncios.</p>

      <h2>5. Sigilo profissional</h2>
      <p>As informações sobre o seu caso, enviadas pelo WhatsApp, por e-mail ou na consulta, são protegidas pelo sigilo profissional da advocacia.</p>

      <h2>6. Com quem os dados são compartilhados</h2>
      <ul>
        <li>Google e Meta, como fornecedores das ferramentas de medição e de anúncios descritas acima;</li>
        <li>WhatsApp (Meta), como meio de comunicação escolhido por você;</li>
        <li>fornecedores de tecnologia que hospedam o site e o sistema de atendimento do escritório;</li>
        <li>autoridades públicas, quando houver obrigação legal ou ordem judicial.</li>
      </ul>
      <p>Alguns desses fornecedores podem armazenar dados fora do Brasil, conforme as próprias políticas de privacidade.</p>

      <h2>7. Por quanto tempo os dados são guardados</h2>
      <p>Os dados de atendimento são guardados pelo tempo necessário para atender você e para cumprir as obrigações legais e profissionais do escritório. Os dados de navegação seguem os prazos das ferramentas do Google e da Meta.</p>

      <h2>8. Os seus direitos</h2>
      <p>Você pode pedir, a qualquer momento, a confirmação de que os seus dados são tratados, o acesso a eles, a correção, a eliminação dos dados desnecessários, informações sobre o compartilhamento e a revogação do consentimento, quando ele for a base do tratamento. Basta escrever para <a href="mailto:adv.larissanaves@gmail.com">adv.larissanaves@gmail.com</a> ou mandar mensagem para o WhatsApp (91) 98635-9017. Você também pode reclamar à Autoridade Nacional de Proteção de Dados (ANPD).</p>

      <h2>9. Como controlar os cookies</h2>
      <p>Você pode apagar ou bloquear cookies nas configurações do seu navegador e ajustar a personalização de anúncios nas configurações da sua conta Google e da Meta. Sem esses cookies, o site continua funcionando normalmente.</p>

      <h2>10. Segurança</h2>
      <p>O escritório adota medidas técnicas e administrativas para proteger os dados, como acesso restrito ao sistema de atendimento e conexão segura (HTTPS) no site.</p>

      <h2>11. Mudanças nesta política</h2>
      <p>Esta política pode ser atualizada. A data da última atualização fica no início da página.</p>
    </article>
  </div>
</section>
'''
    p["noindex"] = False
    salvar(p["arquivo"], montar(p, corpo))


# ---------------------------------------------------------------- blocos

def bloco_topo(eyebrow, h1, lead, msg, trilha=None, botao="Agendar consulta estratégica", b=""):
    tr = ""
    if trilha:
        partes = []
        for href, txt in trilha:
            partes.append(f'<a href="{b}{href}">{e(txt)}</a>' if href else f'<span aria-current="page">{e(txt)}</span>')
        tr = '<nav class="trilha" aria-label="Você está em">' + ' <span class="sep">›</span> '.join(partes) + '</nav>\n      '
    lead_html = f'<p class="lead">{lead}</p>' if lead else ""
    btn = ""
    if botao:
        btn = f'''<div class="acoes">
        <a class="btn btn-primario" href="{wa(msg)}" target="_blank" rel="noopener">{SVG_WA} {e(botao)}</a>
      </div>'''
    return f'''
<section class="pagina-topo">
  <div class="wrap">
      {tr}<span class="eyebrow">{e(eyebrow)}</span>
      <h1>{h1}</h1>
      {lead_html}
      {btn}
  </div>
</section>
'''


def bloco_cartoes(eyebrow, titulo, itens, intro=None, creme=False):
    cards = "\n".join(
        f'      <div class="caixa"><span class="num">{n}</span><h3>{e(t)}</h3><p>{e(d)}</p></div>'
        for n, (t, d) in zip(["i.", "ii.", "iii.", "iv.", "v.", "vi.", "vii.", "viii."], itens))
    cls = "cartoes tres" if len(itens) % 3 == 0 and len(itens) > 4 else "cartoes"
    p = f"\n      <p>{e(intro)}</p>" if intro else ""
    return f'''
<section class="secao{' secao-creme2' if creme else ''}">
  <div class="wrap">
    <div class="cabeca">
      <span class="eyebrow">{e(eyebrow)}</span>
      <h2>{e(titulo)}</h2>
      <hr class="filete">{p}
    </div>
    <div class="{cls}">
{cards}
    </div>
  </div>
</section>
'''


def bloco_sobre(b="", foto="larissa-celular.jpg", w=900, h=778, curto=False):
    extra = "" if curto else '''
      <p>Acredito que o Direito pode ser instrumento de liberdade, recomeço e segurança, e que cada caso vai muito além de um processo: ele representa uma história de vida.</p>'''
    return f'''
<section class="secao secao-creme2">
  <div class="wrap sobre">
    <div class="sobre-foto">
      <img src="{b}assets/ln/img/{foto}" alt="Dra. Larissa Naves" width="{w}" height="{h}" loading="lazy">
    </div>
    <div>
      <span class="eyebrow">Quem conduz o seu caso</span>
      <h2>Dra. Larissa Naves</h2>
      <p class="cargo">Especialista em Direito de Família e Planejamento Patrimonial</p>
      <p>Advogada de Direito de Família e Sucessões, com atuação voltada à proteção patrimonial, ao planejamento sucessório e à defesa dos direitos dos seus clientes.</p>{extra}
      <p>O atendimento é individual e sigiloso: presencial em Belém/PA e online para clientes em outros estados do Brasil e no exterior.</p>
      <div class="assinatura">
        <div><strong>OAB/PA 36.540</strong>Inscrição</div>
        <div><strong>Belém/PA</strong>Presencial e online</div>
      </div>
    </div>
  </div>
</section>
'''


PASSOS = '''
<section class="secao secao-escura">
  <div class="wrap">
    <div class="cabeca centro">
      <span class="eyebrow">Como funciona</span>
      <h2>Um caminho claro desde o primeiro contato.</h2>
      <hr class="filete">
    </div>
    <div class="passos">
      <div class="passo"><h3>Primeiro contato</h3><p>Você conta, pelo WhatsApp, um resumo da sua situação. A conversa é sigilosa e feita diretamente com a advogada.</p></div>
      <div class="passo"><h3>Consulta estratégica</h3><p>Na consulta, presencial ou online, analisamos documentos, riscos e possibilidades do seu caso.</p></div>
      <div class="passo"><h3>Estratégia</h3><p>Você recebe a orientação do melhor caminho, seja acordo, cartório ou processo, e os próximos passos.</p></div>
    </div>
  </div>
</section>
'''


def bloco_ferramenta(titulo, texto, href, botao, b=""):
    return f'''
<section class="secao" style="padding-top:72px;padding-bottom:72px;">
  <div class="wrap">
    <div class="destaque">
      <div>
        <span class="eyebrow">Ferramenta gratuita</span>
        <h2>{e(titulo)}</h2>
        <p>{e(texto)}</p>
        <p><small>Ferramenta informativa, que não dispensa a consulta jurídica.</small></p>
      </div>
      <a class="btn btn-contorno escuro" href="{b}ferramentas/{href}">{e(botao)}</a>
    </div>
  </div>
</section>
'''


def bloco_artigo(titulo, texto, href, botao):
    return f'''
<section class="secao" style="padding-top:72px;padding-bottom:0;">
  <div class="wrap">
    <div class="destaque">
      <div>
        <span class="eyebrow">No blog</span>
        <h2>{e(titulo)}</h2>
        <p>{e(texto)}</p>
      </div>
      <a class="btn btn-contorno escuro" href="{href}">{e(botao)}</a>
    </div>
  </div>
</section>
'''


def bloco_cta(msg, titulo="Vamos conversar sobre o seu caso?", telefone=False):
    tel = '\n    <p class="tel">Ou ligue: <a href="tel:+5591986359017">(91) 98635-9017</a></p>' if telefone else ""
    return f'''
<section class="cta">
  <div class="wrap">
    <h2>{e(titulo)}</h2>
    <p>Envie uma mensagem com um resumo da sua situação. O atendimento é feito diretamente pela Dra. Larissa Naves, com sigilo.</p>
    <a class="btn btn-contorno" href="{wa(msg)}" target="_blank" rel="noopener">Falar no WhatsApp</a>{tel}
  </div>
</section>
'''


def montar(p, corpo, b=""):
    msg = p.get("msg", MSG_PADRAO)
    return cabeca(p, b) + topo(p["arquivo"], b, msg) + corpo + rodape(b, msg)


def salvar(nome, conteudo):
    with open(os.path.join(RAIZ, nome), "w", encoding="utf-8", newline="\n") as f:
        f.write(conteudo)
    print("ok", nome, len(conteudo))


# ---------------------------------------------------------------- páginas de área

def pagina_area(p):
    msg = p["msg"]
    corpo = bloco_topo(p["eyebrow"], p["h1"], p["lead"], msg)
    corpo += bloco_cartoes("Como podemos ajudar", p["titulo_cartoes"], p["cartoes"], p.get("intro_cartoes"))
    corpo += bloco_sobre()
    corpo += PASSOS
    if p.get("artigo"):
        corpo += bloco_artigo(*p["artigo"])
    if p.get("ferramenta"):
        corpo += bloco_ferramenta(*p["ferramenta"])
    corpo += bloco_cta(msg)
    salvar(p["arquivo"], montar(p, corpo))


AREAS = [
    dict(
        arquivo="divorcio.html",
        title="Dra. Larissa Naves | Advogada de Divórcio e Partilha em Belém - PA",
        desc="Advogada especialista em Divórcio e Partilha de Bens em Belém. Divórcio extrajudicial em cartório ou litigioso. Atendimento particular presencial e online.",
        msg="Olá, Dra. Larissa! Vim pelo site e preciso de orientação particular sobre Divórcio e Partilha de Bens.",
        eyebrow="Divórcio e Partilha · Belém/PA e online",
        h1="Divórcio e partilha de bens com <em>segurança jurídica</em>",
        lead="Proteja seus imóveis, empresas e patrimônio antes de assinar qualquer acordo. Atendimento particular e ágil, em cartório (extrajudicial) ou na Justiça.",
        titulo_cartoes="Cada divórcio pede um caminho próprio.",
        cartoes=[
            ("Divórcio em cartório", "Solução rápida e consensual em cartório quando há acordo, reduzindo tempo, desgaste e custos."),
            ("Partilha de imóveis e bens", "Análise estratégica do regime de bens para proteger imóveis, investimentos e participações societárias."),
            ("Divórcio litigioso", "Atuação firme na defesa do seu patrimônio e dos interesses da família quando não há consenso."),
            ("Sigilo e atendimento direto", "Atendimento particular em Belém e online para paraenses em outros estados ou no exterior."),
        ],
        ferramenta=("Checklist de documentos do divórcio", "Veja quais documentos separar antes da consulta e gere a sua lista em PDF, de graça.", "checklist-documentos-divorcio.html", "Abrir o checklist"),
    ),
    dict(
        arquivo="inventario.html",
        title="Dra. Larissa Naves | Advogada de Inventário e Espólio em Belém - PA",
        desc="Advogada especialista em Inventário Judicial e Extrajudicial em Belém. Regularize imóveis e herança dentro do prazo legal de 2 meses para abrir o inventário.",
        msg="Olá, Dra. Larissa! Vim pelo site e preciso de orientação particular sobre Inventário e Partilha de Bens.",
        eyebrow="Inventário · Belém/PA e online",
        h1="Inventário judicial e extrajudicial <em>em Belém</em>",
        lead="Regularize imóveis, contas e bens do espólio com segurança, respeitando o prazo legal de 2 meses para abrir o inventário. Atendimento particular presencial e online.",
        titulo_cartoes="Do primeiro documento à partilha final.",
        cartoes=[
            ("Inventário em cartório", "Via extrajudicial mais ágil quando há consenso entre os herdeiros, mesmo com bens em Belém e herdeiros em outras cidades."),
            ("Prazo legal de 2 meses", "Orientação imediata sobre o prazo para abrir o inventário, para evitar a multa do ITCMD pelo atraso, quando prevista na lei do estado."),
            ("Inventário judicial e litigioso", "Condução completa quando há divergência entre herdeiros, necessidade de alvarás ou quando o caso, com herdeiro menor ou testamento, não puder ser resolvido em cartório."),
            ("Imóveis, contas e sobrepartilha", "Levantamento documental completo, regularização de registros e partilha segura do patrimônio."),
        ],
        ferramenta=("Simulador de prazo do inventário", "Informe a data do falecimento e veja quanto tempo resta do prazo de 2 meses para abrir o inventário.", "simulador-inventario-prazo.html", "Abrir o simulador"),
    ),
    dict(
        arquivo="planejamentopatrimonial.html",
        title="Dra. Larissa Naves | Holding Familiar e Planejamento Patrimonial",
        desc="Advogada especialista em Holding Familiar, Planejamento Sucessório e Proteção Patrimonial em Belém e online. Organize a sucessão em vida e reduza custos e conflitos.",
        msg="Olá, Dra. Larissa! Vim pelo site e gostaria de agendar consultoria sobre Holding Familiar e Planejamento Patrimonial.",
        eyebrow="Planejamento Patrimonial e Sucessório",
        h1="Holding familiar e <em>planejamento patrimonial</em>",
        lead="Organize a sucessão dos seus bens em vida, proteja o patrimônio da família e planeje para reduzir custos, demora e conflitos de um futuro inventário.",
        titulo_cartoes="Instrumentos sob medida para a sua família.",
        cartoes=[
            ("Holding familiar", "Estruturação societária para proteção de imóveis e empresas familiares, com governança e sucessão organizada."),
            ("Economia no inventário", "Planejamento dentro da lei para reduzir custos sucessórios e o risco de bens da família ficarem bloqueados no futuro."),
            ("Testamento e doação com usufruto", "Instrumentos jurídicos personalizados, mantendo o controle e os rendimentos dos bens em vida."),
            ("Pacto antenupcial e união estável", "Definição clara do regime de bens para proteger o patrimônio anterior e empresarial."),
        ],
        ferramenta=("Simulador de regime de bens", "Compare, de forma educativa, como cada regime de bens trata o patrimônio do casal.", "simulador-regime-de-bens.html", "Abrir o simulador"),
    ),
    dict(
        arquivo="guardadefilhos.html",
        title="Advogada de Guarda de Filhos em Belém | Larissa Naves – Direito de Família",
        desc="Advogada especializada em Direito de Família em Belém. Orientação jurídica sobre guarda de filhos, guarda compartilhada e definição judicial da guarda.",
        og_title="Guarda de Filhos em Belém | Dra. Larissa Naves – Direito de Família",
        msg="Olá, Dra. Larissa! Vim pelo site e preciso de orientação sobre Guarda de Filhos.",
        eyebrow="Guarda de Filhos · Belém/PA e online",
        h1="Guarda de filhos com <em>cuidado</em> e segurança",
        lead="Quando o assunto é seu filho, cada decisão importa. Tenha orientação jurídica especializada para definir a guarda com segurança e garantir o melhor para o futuro dele.",
        titulo_cartoes="Sempre a partir do melhor interesse da criança.",
        cartoes=[
            ("Guarda compartilhada", "Orientação sobre a divisão de responsabilidades e decisões entre pai e mãe, com rotina clara para a criança."),
            ("Guarda unilateral", "Atuação nos casos em que a guarda com apenas um dos pais é a melhor solução para a criança."),
            ("Mudança de guarda", "Avaliação e pedido de alteração da guarda quando a situação da família muda."),
            ("Acordo de guarda e convivência", "Formalização de acordo entre os pais, com regras de convivência, férias e datas especiais."),
        ],
    ),
    dict(
        arquivo="pensaoalimenticia.html",
        title="Pensão Alimentícia em Belém | Dra. Larissa Naves – Direito de Família",
        desc="A Dra. Larissa Naves, advogada especializada em Direito de Família em Belém, oferece orientação jurídica em casos de pensão alimentícia, revisão e execução de alimentos.",
        msg="Olá, Dra. Larissa! Vim pelo site e preciso de orientação sobre Pensão Alimentícia.",
        eyebrow="Pensão Alimentícia · Belém/PA e online",
        h1="Pensão alimentícia com <em>segurança</em> e justiça",
        lead="Quando se trata do sustento do seu filho, não pode haver erros. Tenha orientação jurídica especializada para definir ou revisar a pensão com segurança e justiça.",
        titulo_cartoes="Da fixação à cobrança da pensão.",
        cartoes=[
            ("Fixação de pensão", "Pedido de pensão com base nas necessidades de quem recebe e nas possibilidades de quem paga."),
            ("Revisão da pensão", "Pedido de aumento ou de redução do valor quando a situação financeira de alguma das partes muda."),
            ("Cobrança de pensão atrasada", "Execução dos valores em atraso, pelos meios que a lei prevê."),
            ("Exoneração", "Orientação sobre o fim da obrigação de pagar pensão, quando cabível."),
        ],
        artigo=("Tabela de pensão alimentícia 2027", "Veja quanto fica a pensão fixada em salário mínimo com o novo valor previsto para 2027 e calcule a sua.", "post__pensao-alimenticia-2027-salario-minimo.html", "Ver a tabela 2027"),
        ferramenta=("Calculadora de gastos e pensão", "Organize os gastos mensais da criança antes da consulta, de graça.", "calculadora-pensao-alimenticia.html", "Abrir a calculadora"),
    ),
    dict(
        arquivo="regulamentacaovisitas.html",
        title="Regulamentação de Visitas em Belém | Dra. Larissa Naves – Direito de Família",
        desc="A Dra. Larissa Naves, advogada especializada em Direito de Família em Belém, oferece orientação jurídica em casos de regulamentação de visitas e convivência familiar.",
        msg="Olá, Dra. Larissa! Vim pelo site e preciso de orientação sobre Regulamentação de Visitas.",
        eyebrow="Convivência e Visitas · Belém/PA e online",
        h1="Regulamentação de visitas e <em>convivência</em>",
        lead="Definir regras claras de convivência evita conflitos e protege o bem-estar do seu filho. Tenha orientação jurídica especializada para regulamentar as visitas com segurança.",
        titulo_cartoes="Regras claras para a rotina da família.",
        cartoes=[
            ("Regulamentação da convivência", "Definição dos dias, horários e da forma de convivência da criança com cada um dos pais."),
            ("Férias e datas especiais", "Organização de férias escolares, aniversários, Natal, Dia das Mães e Dia dos Pais."),
            ("Revisão do regime de visitas", "Ajuste das regras quando a rotina da criança ou da família muda."),
            ("Acordo de convivência", "Formalização de acordo entre os pais, com segurança jurídica e menos desgaste."),
        ],
    ),
    dict(
        arquivo="reconhecimentouniaoestavel.html",
        title="Reconhecimento de União Estável em Belém | Dra. Larissa Naves – Direito de Família",
        desc="A Dra. Larissa Naves, advogada especializada em Direito de Família em Belém, presta orientação jurídica em reconhecimento e dissolução de união estável.",
        msg="Olá, Dra. Larissa! Vim pelo site e preciso de orientação sobre União Estável.",
        eyebrow="União Estável · Belém/PA e online",
        h1="Reconhecimento de <em>união estável</em>",
        lead="Formalizar ou reconhecer a união estável ajuda a comprovar a relação e a defender os seus direitos. Tenha orientação jurídica especializada para formalizar sua relação com segurança.",
        titulo_cartoes="Formalizar, reconhecer ou encerrar.",
        cartoes=[
            ("Escritura em cartório", "Formalização da união estável em cartório, com a escolha do regime de bens do casal."),
            ("Reconhecimento na Justiça", "Ação para reconhecer a união quando não há documento ou não há acordo entre as partes."),
            ("Dissolução e partilha", "Encerramento da união estável, em cartório ou na Justiça, com a divisão dos bens."),
            ("Após o falecimento do companheiro", "Reconhecimento da união para garantir os direitos do companheiro sobrevivente, inclusive na herança."),
        ],
        ferramenta=("Simulador de regime de bens", "Compare, de forma educativa, como cada regime de bens trata o patrimônio do casal.", "simulador-regime-de-bens.html", "Abrir o simulador"),
    ),
    dict(
        arquivo="investigacaopaternidade.html",
        title="Investigação de Paternidade em Belém | Dra. Larissa Naves – Direito de Família",
        desc="A Dra. Larissa Naves, advogada especializada em Direito de Família em Belém, presta orientação jurídica em investigação de paternidade e reconhecimento de filiação.",
        msg="Olá, Dra. Larissa! Vim pelo site e preciso de orientação sobre Investigação de Paternidade.",
        eyebrow="Paternidade · Belém/PA e online",
        h1="Investigação de <em>paternidade</em>",
        lead="O reconhecimento da paternidade garante direitos e dignidade. Tenha orientação jurídica especializada para buscar a verdade e assegurar tudo o que é devido.",
        titulo_cartoes="Filiação reconhecida, direitos garantidos.",
        cartoes=[
            ("Ação de investigação", "Pedido na Justiça para reconhecer a paternidade quando o pai não a reconhece voluntariamente."),
            ("Exame de DNA", "Orientação sobre o exame e sobre como ele é pedido e realizado no processo."),
            ("Reconhecimento voluntário", "Formalização do reconhecimento quando há concordância do pai."),
            ("Nome, pensão e herança", "Os reflexos do reconhecimento: inclusão do nome do pai, pensão alimentícia e direitos sucessórios."),
        ],
    ),
]


# ---------------------------------------------------------------- pacto antenupcial (carro-chefe 2027)

def pagina_pacto():
    p = dict(
        arquivo="pactoantenupcial.html",
        title="Pacto Antenupcial em Belém | Dra. Larissa Naves – Proteção do Patrimônio do Casal",
        desc="Advogada especialista em pacto antenupcial, união estável e regime de bens em Belém e online. Proteja empresa, patrimônio anterior e herança antes do casamento.",
        msg="Olá, Dra. Larissa! Vim pelo site e gostaria de agendar uma consulta estratégica sobre Pacto Antenupcial.",
    )
    msg = p["msg"]
    corpo = bloco_topo("Proteção do patrimônio do casal",
                       "Pacto antenupcial: <em>planejar antes</em> do sim",
                       "O pacto antenupcial é feito em cartório, antes do casamento. Nele o casal escolhe o regime de bens e define, com clareza, o que é de cada um e o que será construído a dois.",
                       msg, botao="Agendar consulta estratégica")
    corpo += bloco_cartoes("Como podemos ajudar", "Para quem quer casar com tranquilidade sobre o patrimônio.", [
        ("Escolha do regime de bens", "Sem pacto, vale, em regra, a comunhão parcial. Com ele, o casal pode escolher a separação de bens, a comunhão universal, a participação final nos aquestos ou regras próprias."),
        ("Empresa e patrimônio anterior", "Para empresários, profissionais liberais e quem já tem imóveis, investimentos ou herança a receber."),
        ("Segundo casamento", "Organização do patrimônio já construído e da relação com filhos de outra união."),
        ("Escritura e registro", "O pacto só vale se feito por escritura pública e só produz efeitos perante terceiros depois de registrado no Registro de Imóveis do domicílio do casal."),
    ])
    corpo += bloco_cartoes("Já vivem juntos?", "União estável e mudança de regime.", [
        ("Contrato de união estável", "Na união estável, sem contrato escrito entre os companheiros, aplica-se, em regra, a comunhão parcial. O contrato permite definir outras regras para os bens."),
        ("Alteração do regime de bens", "Quem já é casado pode mudar o regime com autorização judicial, em pedido motivado de ambos os cônjuges, ressalvados os direitos de terceiros."),
    ], creme=True)
    corpo += bloco_sobre()
    corpo += PASSOS
    corpo += bloco_ferramenta("Simulador de regime de bens", "Compare, de forma educativa, como cada regime de bens trata o patrimônio do casal.", "simulador-regime-de-bens.html", "Abrir o simulador")
    corpo += bloco_cta(msg, "Vamos planejar o patrimônio de vocês?")
    salvar(p["arquivo"], montar(p, corpo))


# ---------------------------------------------------------------- divórcio PA (página de anúncio)

def pagina_divorciopa():
    p = dict(
        arquivo="divorciopa.html",
        title="Advogado de Divórcio em Belém PA | Larissa Naves Advocacia",
        desc="Orientação jurídica para divórcio em Belém e no Pará. Atendimento online com suporte especializado para processos consensuais e litigiosos.",
        msg="Olá, vim pelo site e gostaria de orientação sobre divórcio.",
    )
    msg = p["msg"]
    corpo = bloco_topo("Divórcio · Belém e todo o Pará",
                       "O divórcio não é o fim, mas o <em>início de uma nova fase</em>.",
                       "Com orientação jurídica adequada, é possível conduzir esse momento com mais segurança e clareza. Atendimento em Belém (PA) e em todo o Pará, com suporte em divórcio consensual e litigioso.",
                       msg, botao="Falar no WhatsApp")
    corpo += bloco_cartoes("Atuamos em", "Fale com uma advogada e entenda quais caminhos podem ser avaliados no seu caso.", [
        ("Divórcio consensual", "Acompanhamento jurídico para casos em que há acordo entre as partes, buscando uma solução mais simples e organizada."),
        ("Divórcio litigioso", "Atuação em situações de conflito, com condução jurídica adequada para garantir seus direitos durante o processo."),
        ("Partilha de bens", "Orientação sobre divisão de patrimônio, respeitando o regime de bens e as particularidades de cada caso."),
        ("Guarda de filhos", "Suporte jurídico para definição de guarda, sempre considerando o melhor interesse da criança."),
        ("Pensão alimentícia", "Análise e orientação sobre fixação, revisão ou adequação de pensão alimentícia."),
        ("Regulamentação de visitas", "Definição de convivência familiar de forma equilibrada e juridicamente estruturada."),
    ])
    corpo += bloco_sobre()
    corpo += PASSOS
    corpo += bloco_cta(msg, "Conte o seu caso pelo WhatsApp", telefone=True).replace('<section class="cta">', '<section class="cta" id="contato-whatsapp">')
    salvar(p["arquivo"], montar(p, corpo))


# ---------------------------------------------------------------- serviços

# As 5 páginas de serviço antigas do Wix foram juntadas às páginas novas em 06/12/2026 (pedido da Lary).
# O endereço antigo continua existindo e leva à página nova (ver REDIRECIONAR), para não perder o Google.
# A "Consultoria para advogados" continua como página própria (a Lary ainda oferece o serviço).
REDIRECIONAR = [
    ("service-page__consultoria-individualizada.html", "agende.html", "Agende sua consulta"),
    ("service-page__acordos.html", "divorcio.html", "Divórcio"),
    ("service-page__extrajudicial.html", "divorcio.html", "Divórcio"),
    ("service-page__processos-litigiosos.html", "divorcio.html", "Divórcio"),
    ("service-page__planejamento-patrimonial.html", "planejamentopatrimonial.html", "Planejamento patrimonial"),
]

OUTROS_LINKS = [
    ("agende.html", "Consulta estratégica"),
    ("divorcio.html", "Divórcio"),
    ("inventario.html", "Inventário"),
    ("pactoantenupcial.html", "Pacto antenupcial"),
    ("planejamentopatrimonial.html", "Planejamento patrimonial"),
]

SERVICOS = [
    dict(
        arquivo="service-page__consultoria-jur-dica-para-advogados.html",
        nome="Consultoria para advogados",
        title="Consultoria Jurídica para Advogados | Larissa Naves Advocacia",
        desc="Consultoria jurídica especializada em Direito de Família e Sucessões para advogados, com suporte técnico e estratégico da Dra. Larissa Naves.",
        lead="Suporte técnico e estratégico em Família e Sucessões para colegas advogados.",
        msg="Olá, Dra. Larissa! Sou advogado(a) e gostaria de saber mais sobre a consultoria jurídica para advogados.",
        corpo=[
            "A consultoria para advogados oferecida pelo escritório Larissa Naves Advocacia Estratégica é voltada a profissionais que desejam atuar ou se posicionar de forma estratégica nas áreas de Direito de Família, contratos familiares e planejamento patrimonial e sucessório, com segurança técnica e diferenciação no mercado jurídico.",
            "O objetivo é auxiliar advogados na estruturação de serviços de alto valor, desenvolvimento de soluções personalizadas para seus clientes e condução técnica de casos que envolvem proteção patrimonial, organização sucessória e prevenção de conflitos familiares.",
            "A consultoria abrange orientação prática, análise de casos concretos, apoio na elaboração de estratégias jurídicas, estruturação de contratos familiares e posicionamento profissional para atuação junto a clientes de maior complexidade e patrimônio relevante.",
            "O objetivo é proporcionar ao advogado maior segurança, clareza e sofisticação em sua atuação, permitindo a construção de uma advocacia mais estratégica, valorizada e alinhada às demandas contemporâneas de proteção patrimonial e familiar.",
        ],
    ),
]


def pagina_servico(s):
    s.setdefault("msg", f"Olá, Dra. Larissa! Vim pelo site e gostaria de saber mais sobre o serviço: {s['nome']}.")
    msg = s["msg"]
    corpo = bloco_topo("Serviço", e(s["nome"]), e(s["lead"]), msg,
                       trilha=[("index.html", "Início"), ("index.html#servicos", "Serviços"), (None, s["nome"])])
    partes = []
    for bl in s["corpo"]:
        if isinstance(bl, tuple):
            intro, itens = bl
            partes.append(f"<p>{e(intro)}</p>\n<ul>\n" + "\n".join(f"  <li>{e(i)}</li>" for i in itens) + "\n</ul>")
        else:
            partes.append(f"<p>{e(bl)}</p>")
    texto = "\n".join(partes)
    corpo += f'''
<section class="secao">
  <div class="wrap duas-colunas">
    <div class="texto">
      <span class="eyebrow">Descrição do serviço</span>
      <hr class="filete">
{texto}
      <p>Atendimento em Belém e online para todo o Brasil.</p>
    </div>
    <aside class="lateral">
      <div class="caixa">
        <h3>Fale com a Dra. Larissa</h3>
        <p>Atendimento particular, individual e sigiloso.</p>
        <ul class="contatos">
          <li><a href="{wa(msg)}" target="_blank" rel="noopener">WhatsApp (91) 98635-9017</a></li>
          <li><a href="mailto:adv.larissanaves@gmail.com">adv.larissanaves@gmail.com</a></li>
          <li>Belém/PA</li>
        </ul>
        <a class="btn btn-primario" href="{wa(msg)}" target="_blank" rel="noopener">Agendar consulta</a>
      </div>
      <div class="caixa outros">
        <h3>Veja também</h3>
        <ul>
''' + "\n".join(f'          <li><a href="{h}">{e(n)}</a></li>' for h, n in OUTROS_LINKS) + '''
        </ul>
      </div>
    </aside>
  </div>
</section>
'''
    corpo += bloco_cta(msg)
    salvar(s["arquivo"], montar(s, corpo))


# ---------------------------------------------------------------- endereços antigos (redirecionamento)

def pagina_redirecionamento(antigo, novo, nome):
    url = SITE + novo
    html_ = f'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(nome)} | Larissa Naves Advocacia</title>
<link rel="canonical" href="{url}">
<meta http-equiv="refresh" content="0; url={novo}">
<script>location.replace("{novo}" + location.search + location.hash);</script>
</head>
<body>
<p>Esta página mudou de endereço. <a href="{novo}">Clique aqui para abrir: {e(nome)}</a>.</p>
</body>
</html>
'''
    salvar(antigo, html_)


# ---------------------------------------------------------------- agende

def pagina_agende():
    p = dict(arquivo="agende.html",
             title="Agende sua Consulta | Dra. Larissa Naves Advogada",
             desc="Agende sua consulta com a Dra. Larissa Naves, advogada especialista em Direito de Família. Atendimento online e personalizado para todo o Brasil.")
    msg = MSG_PADRAO
    corpo = bloco_topo("Agendamento", "Agende sua <em>consulta</em>",
                       "Agende sua consulta com a Dra. Larissa Naves e receba orientação jurídica especializada em Direito de Família. Cada caso é analisado com atenção, sigilo e estratégia personalizada, para que você tenha segurança na melhor decisão.",
                       msg, botao="Agendar pelo WhatsApp")
    corpo += f'''
<section class="secao">
  <div class="wrap duas-colunas">
    <div class="texto">
      <span class="eyebrow">Como agendar</span>
      <h2>Presencial em Belém ou online, onde você estiver.</h2>
      <hr class="filete">
      <p>O atendimento online atende clientes em todo o Brasil e no exterior, com praticidade e conforto. Em Belém, a consulta também pode ser presencial, no escritório.</p>
      <p>Clique no botão e fale diretamente pelo WhatsApp para agendar a sua consulta. Se preferir, envie já um breve resumo da sua situação: a conversa é sigilosa.</p>
      <div class="acoes-linha">
        <a class="btn btn-primario" href="{wa(msg)}" target="_blank" rel="noopener">{SVG_WA} Agendar pelo WhatsApp</a>
      </div>
    </div>
    <aside class="lateral">
      <div class="caixa">
        <h3>Contato</h3>
        <ul class="contatos">
          <li><a href="{wa(msg)}" target="_blank" rel="noopener">WhatsApp (91) 98635-9017</a></li>
          <li><a href="tel:+5591986359017">Telefone (91) 98635-9017</a></li>
          <li><a href="mailto:adv.larissanaves@gmail.com">adv.larissanaves@gmail.com</a></li>
          <li>Belém/PA</li>
          <li><a href="https://www.instagram.com/adv_larissanaves" target="_blank" rel="noopener">Instagram @adv_larissanaves</a></li>
        </ul>
      </div>
    </aside>
  </div>
</section>
'''
    corpo += PASSOS
    corpo += bloco_sobre()
    salvar(p["arquivo"], montar(p, corpo))


# ---------------------------------------------------------------- blog

POST = dict(
    arquivo="post__como-funciona-o-div-rcio-no-brasil-entenda-os-seus-direitos.html",
    title="Como Funciona o Divórcio no Brasil? Entenda os Seus Direitos.",
    titulo="Como funciona o divórcio no Brasil? Entenda os seus direitos.",
    desc="Entenda como funciona o divórcio no Brasil (consensual, litigioso e em cartório), partilha de bens, guarda e pensão. Guia por Dra. Larissa Naves.",
    imagem="assets/img/133f2603061bc6b3.webp",
    resumo="O que é o divórcio, as duas formas de fazê-lo e as questões que ele envolve: bens, filhos e pensão.",
    og_type="article",
    og_image="assets/img/5c2111ef0dae5e9b.png",
    msg="Olá, Dra. Larissa! Li o artigo sobre divórcio no site e gostaria de orientação sobre o meu caso.",
)


def pagina_blog():
    p = dict(arquivo="blog.html",
             title="Blog Direito de Família | Dra. Larissa Naves Advogada",
             desc="Artigos sobre pacto antenupcial, regime de bens, pensão alimentícia, divórcio e inventário, em linguagem simples, pela Dra. Larissa Naves.")
    corpo = bloco_topo("Blog", "Artigos sobre <em>Direito de Família</em>",
                       "Conteúdo informativo sobre divórcio, inventário, pensão alimentícia e planejamento patrimonial, em linguagem simples.",
                       MSG_PADRAO, botao=None)
    cards_novos = "\n".join(f'''      <a class="post-card" href="{p["arquivo"]}">
        {capa_post(p)}
        <div>
          <span class="eyebrow">{e(p["categoria"])}</span>
          <h2>{e(p["titulo"])}</h2>
          <p>{e(p["resumo"])}</p>
          <span class="mais">Ler o artigo</span>
        </div>
      </a>''' for p in POSTS_NOVOS)
    corpo += f'''
<section class="secao">
  <div class="wrap">
    <div class="posts">
{cards_novos}
      <a class="post-card" href="{POST["arquivo"]}">
        <img src="{POST["imagem"]}" alt="" width="454" height="341" loading="lazy">
        <div>
          <span class="eyebrow">Divórcio</span>
          <h2>{e(POST["titulo"])}</h2>
          <p>{e(POST["resumo"])}</p>
          <span class="mais">Ler o artigo</span>
        </div>
      </a>
    </div>
  </div>
</section>
'''
    corpo += bloco_cta(MSG_PADRAO)
    salvar(p["arquivo"], montar(p, corpo))


def pagina_post():
    p = dict(POST)
    p["jsonld_extra"] = '''
<script type="application/ld+json">
{"@context": "https://schema.org", "@type": "Article", "headline": "Como Funciona o Divórcio no Brasil? Entenda os Seus Direitos.", "image": "https://larissanavesadvocacia.com.br/assets/img/5c2111ef0dae5e9b.png", "author": {"@type": "Organization", "name": "Larissa Naves Advocacia"}, "publisher": {"@type": "Organization", "name": "Larissa Naves Advocacia", "logo": {"@type": "ImageObject", "url": "https://larissanavesadvocacia.com.br/assets/ln/img/og-logo.jpg"}}, "mainEntityOfPage": "https://larissanavesadvocacia.com.br/post__como-funciona-o-div-rcio-no-brasil-entenda-os-seus-direitos.html"}
</script>'''
    msg = p["msg"]
    corpo = bloco_topo("Blog · Divórcio", e(p["titulo"]), None, msg, botao=None,
                       trilha=[("index.html", "Início"), ("blog.html", "Blog"), (None, "Divórcio")])
    corpo += f'''
<section class="secao">
  <div class="wrap">
    <article class="texto artigo">
      <p class="autor">Por Larissa Naves Advocacia · Dra. Larissa Naves, OAB/PA 36.540</p>
      <img class="capa" src="assets/img/5c2111ef0dae5e9b.png" alt="Ilustração sobre divórcio" width="740" height="493">
      <p>O divórcio é o procedimento legal que encerra o vínculo matrimonial, permitindo que ambas as partes possam seguir suas vidas de forma independente.</p>
      <p>No Brasil, não é necessário apresentar um motivo para se divorciar. Basta que um ou ambos os cônjuges manifestem essa vontade.</p>
      <h2>As duas formas de divórcio</h2>
      <ul>
        <li><strong>Divórcio consensual:</strong> quando há acordo. Pode ser feito na Justiça ou em cartório, com advogado ou defensor público. Havendo filhos menores ou incapazes, o cartório só é possível depois que a Justiça resolver a guarda, a convivência e a pensão deles (Código de Processo Civil, art. 733, e Resolução CNJ nº 35/2007, art. 34, § 2º).</li>
        <li><strong>Divórcio litigioso:</strong> quando não há acordo e é necessário que o juiz decida. A falta de acordo sobre os bens não impede o divórcio: a partilha pode ficar para depois (Código Civil, art. 1.581).</li>
      </ul>
      <h2>O que o divórcio envolve</h2>
      <p>Além da dissolução do casamento, o divórcio envolve questões importantes, como:</p>
      <ul>
        <li>partilha de bens;</li>
        <li>guarda dos filhos;</li>
        <li>pensão alimentícia.</li>
      </ul>
      <p>Cada caso deve ser analisado de forma individualizada, especialmente quando há patrimônio a proteger.</p>
      <p>A orientação jurídica adequada é essencial para garantir segurança e evitar prejuízos futuros.</p>
      <p>A Dra. Larissa Naves é advogada especialista em Direito de Família e atua auxiliando clientes em Belém e em todo o Brasil.</p>
      <p class="aviso">Conteúdo informativo, que não substitui a consulta com advogada. Leia também: <a href="divorcio.html">Divórcio e partilha de bens</a> · <a href="ferramentas/checklist-documentos-divorcio.html">Checklist de documentos do divórcio</a>.</p>
    </article>
  </div>
</section>
'''
    corpo += bloco_cta(msg)
    salvar(p["arquivo"], montar(p, corpo))


# ---------------------------------------------------------------- artigos novos do blog (06/12/2026)
# Fundamentação conferida em 06/12/2026: Código Civil e CPC no Planalto (vigentes; a reforma do Código
# Civil, PL 4/2025, segue em comissão no Senado); STF Tema 1.236 no portal do STF; salário mínimo de
# 2026 pelo Decreto nº 12.797/2025 e previsão de 2027 pelo PLOA 2027 (Ministério do Planejamento).
# Quando o decreto do salário mínimo de 2027 sair, trocar os valores do artigo de pensão.

def tabela(cab, linhas, num=()):
    cls = lambda i: ' class="num"' if i in num else ""
    th = "".join(f"<th{cls(i)}>{c}</th>" for i, c in enumerate(cab))
    trs = "\n".join("<tr>" + "".join(f"<td{cls(i)}>{c}</td>" for i, c in enumerate(l)) + "</tr>" for l in linhas)
    return f'<div class="tabela"><table>\n<thead><tr>{th}</tr></thead>\n<tbody>\n{trs}\n</tbody></table></div>'


def brl(v, dec=2):
    s = f"{v:,.{dec}f}"
    return s.replace(",", "X").replace(".", ",").replace("X", ".")


# Salário mínimo usado no artigo "Tabela de pensão alimentícia 2027" (tabela, calculadora e perguntas).
# 2026: Decreto nº 12.797/2025. 2027: previsão com o INPC de novembro (trocar pelo valor do decreto quando sair).
SM_2026 = 1621.00
SM_2027 = 1743.00
SM_2027_PREVISAO = True

_PCTS_2027 = [(10, "10% do mínimo"), (15, "15% do mínimo"), (20, "20% do mínimo"), (25, "25% do mínimo"),
              (30, "30% do mínimo"), (35, "35% do mínimo"), (40, "40% do mínimo"), (50, "50% do mínimo (meio salário)"),
              (100, "1 salário mínimo")]
LINHAS_PENSAO_2027 = [[rot, f"R$ {brl(SM_2026 * p / 100)}", f"R$ {brl(SM_2027 * p / 100)}",
                       f"R$ {brl((SM_2027 - SM_2026) * p / 100)}"] for p, rot in _PCTS_2027]

_prev = "previsto " if SM_2027_PREVISAO else ""
CALC_PENSAO_2027 = f'''
<div class="calc-pensao" id="calculadora">
  <p class="calc-titulo">Calcule a sua pensão em 2027</p>
  <form class="calc-form" onsubmit="return false">
    <label for="calc-pct">Percentual do salário mínimo na decisão ou no acordo</label>
    <div class="calc-linha">
      <input id="calc-pct" type="number" inputmode="decimal" min="1" max="1000" step="0.01" placeholder="Ex.: 30">
      <span>%</span>
    </div>
  </form>
  <div class="calc-res" id="calc-res" aria-live="polite">Digite o percentual para ver o valor.</div>
  <p class="calc-nota">Calculadora informativa, que não dispensa a consulta jurídica. Usa o salário mínimo de 2026 (R$ {brl(SM_2026)}) e o {_prev}para 2027 (R$ {brl(SM_2027)}). <a href="ferramentas/reajuste-pensao-salario-minimo.html">Abrir a calculadora completa</a>, com a diferença acumulada se o valor antigo continuar sendo pago.</p>
</div>
<script>
(function () {{
  var A = {SM_2026}, N = {SM_2027}, prev = {"true" if SM_2027_PREVISAO else "false"};
  var inp = document.getElementById('calc-pct'), out = document.getElementById('calc-res');
  var f = function (v) {{ return v.toLocaleString('pt-BR', {{ style: 'currency', currency: 'BRL' }}); }};
  inp.addEventListener('input', function () {{
    var p = parseFloat(String(inp.value).replace(',', '.'));
    if (!(p > 0) || p > 1000) {{ out.textContent = 'Digite o percentual para ver o valor.'; return; }}
    var a = Math.round(A * p) / 100, n = Math.round(N * p) / 100;
    out.innerHTML = '<span>Em 2026: <strong>' + f(a) + '</strong></span>' +
      '<span>Em 2027' + (prev ? ' (previsão)' : '') + ': <strong>' + f(n) + '</strong></span>' +
      '<span>A mais por mês: <strong>' + f(Math.round((n - a) * 100) / 100) + '</strong></span>';
  }});
}})();
</script>
'''

def _v27(p):
    return "R$ " + brl(SM_2027 * p / 100)

FAQ_PENSAO_2027 = [
    ("Quanto vai ser a pensão de 30% do salário mínimo em 2027?",
     f"Com o salário mínimo {_prev}de R$ {brl(SM_2027)}, a pensão de 30% vai a {_v27(30)} por mês. Em 2026 ela é de R$ {brl(SM_2026 * 0.30)}."
     + (" O valor final depende do decreto do salário mínimo de 2027." if SM_2027_PREVISAO else "")),
    ("Quanto vai ser a pensão de 25% do salário mínimo em 2027?",
     f"Com o salário mínimo {_prev}de R$ {brl(SM_2027)}, a pensão de 25% vai a {_v27(25)} por mês. Em 2026 ela é de R$ {brl(SM_2026 * 0.25)}."),
    ("Quanto é meio salário mínimo de pensão em 2027?",
     f"Meio salário mínimo (50%) vai a {_v27(50)} por mês em 2027, com o salário mínimo {_prev}de R$ {brl(SM_2027)}. Em 2026 é de R$ {brl(SM_2026 * 0.50)}."),
    ("A pensão aumenta sozinha quando o salário mínimo sobe?",
     "Se a decisão ou o acordo fixou a pensão em percentual do salário mínimo, sim: o valor muda a partir do mês em que o novo salário mínimo entra em vigor, sem precisar de nova ação. Se a pensão é um percentual do salário de quem paga, ela acompanha esse salário, e não o mínimo. Se é um valor fixo em reais, segue o índice de correção previsto na decisão ou no acordo ou, se ele não constar, um índice oficial (Código Civil, art. 1.710)."),
    ("E se quem paga continuar pagando o valor antigo?",
     "A diferença de cada mês fica em atraso e pode ser cobrada depois, com correção. Guarde os comprovantes de pagamento e a decisão ou o acordo que fixou a pensão, e procure orientação jurídica."),
]


POSTS_NOVOS = [
    # Fundamentação dos quatro artigos abaixo conferida em 15/12/2026: CPC (arts. 23, 46, 48, 53, 65, 236, 256, 334,
    # 611, 615, 616, 617, 731, 733 e 961), Código Civil (arts. 1.544, 1.581 e 1.784), LINDB (art. 18), CF (arts. 155 e 226)
    # e EC 132/2023 (art. 17) no Planalto; Resolução CNJ 35/2007 e Provimento CNJ 149/2023 (arts. 286 a 313, 464 e 465)
    # no portal do CNJ. Sem promessa de resultado, preço ou prazo, e com o endereço real do escritório (Prov. OAB 205/2021).
    dict(
        arquivo="post__divorcio-online-como-funciona.html",
        title="Divórcio online: como funciona em qualquer estado | Larissa Naves",
        titulo="Divórcio online: como funciona para quem mora em qualquer estado",
        desc="É possível se divorciar sem sair de casa? Entenda o divórcio online em cartório, por videoconferência, e na Justiça, com ou sem acordo e com filhos menores.",
        resumo="Em muitos casos, dá para se divorciar a distância, em cartório ou na Justiça. Veja quando é possível, o que é preciso e o que muda quando há filhos menores.",
        categoria="Divórcio",
        data="15 de dezembro de 2026",
        iso="2026-12-15",
        msg="Olá, Dra. Larissa! Li o artigo sobre divórcio online e gostaria de orientação sobre o meu caso.",
        corpo='''
<p>Muita gente adia o divórcio por morar longe, trabalhar muito ou não querer encontrar o ex. A boa notícia é que, <strong>em muitos casos, o divórcio pode ser feito a distância</strong>. Ele não é um formulário de internet: é um ato oficial, feito em cartório ou na Justiça, com a participação de advogado ou defensor público.</p>

<h2>Dá para se divorciar sem sair de casa?</h2>
<p>Em regra, sim, por dois caminhos:</p>
''' + tabela(["Situação do casal", "Caminho possível"], [
            ["<strong>Há acordo e não há filhos menores ou incapazes</strong>", "Cartório ou Justiça, à escolha do casal (CPC, arts. 731 e 733)."],
            ["<strong>Há acordo e há filhos menores ou incapazes</strong>", "Justiça. O cartório só é possível depois que a Justiça resolver a guarda, a convivência e a pensão deles (Resolução CNJ nº 35/2007, art. 34, § 2º)."],
            ["<strong>Não há acordo</strong>", "Justiça."],
        ]) + '''

<h2>Divórcio online em cartório</h2>
<p>O divórcio em cartório é feito por <strong>escritura pública</strong>. Na versão eletrônica, tudo passa pelo <strong>e-Notariado</strong>, a plataforma oficial dos cartórios de notas. São exigidas, entre outros requisitos (Provimento CNJ nº 149/2023, art. 286):</p>
<ul>
  <li>uma <strong>videoconferência</strong> com o cartório, em que cada um confirma a sua vontade;</li>
  <li>a <strong>assinatura digital</strong> das partes, feita pelo e-Notariado;</li>
  <li>a assinatura do tabelião, com certificado digital.</li>
</ul>
<p>Também é permitido o formato <strong>híbrido</strong>: um assina no cartório e o outro, a distância (art. 313). Outra opção é ser representado por procuração pública, com poderes especiais e prazo de validade de 30 dias (Resolução CNJ nº 35/2007, art. 36).</p>
<div class="destaque"><p><strong>Atenção à escolha do cartório:</strong> na escritura presencial, o casal pode escolher qualquer cartório de notas do país (Resolução CNJ nº 35/2007, art. 1º). Na escritura eletrônica, há regras que limitam qual cartório pode atender, ligadas, por exemplo, ao local do imóvel ou ao domicílio (Provimento CNJ nº 149/2023, arts. 289 e 302). Confirme com o cartório antes de começar.</p></div>

<h2>Divórcio a distância na Justiça</h2>
<p>O pedido é feito pelo advogado, em regra por processo eletrônico. A lei admite atos por videoconferência e audiência de conciliação por meio eletrônico (CPC, arts. 236, § 3º, e 334, § 7º), mas cabe ao juiz definir como cada ato será realizado. Por isso, não dá para garantir que nenhum comparecimento será necessário.</p>
<p>Havendo acordo, o casal pode pedir em conjunto a homologação do divórcio, com as regras sobre bens, pensão, guarda e convivência com os filhos (CPC, art. 731).</p>

<h2>E se o outro não quiser se divorciar?</h2>
<p>O divórcio pode ser pedido por apenas um dos cônjuges. A Constituição não exige motivo nem prazo mínimo de casamento ou de separação (art. 226, § 6º). Sem acordo, o pedido é feito na Justiça.</p>

<h2>É preciso dividir os bens na mesma hora?</h2>
<p>Não. O divórcio pode ser concedido sem a partilha, que pode ficar para depois (Código Civil, art. 1.581). Adiar, porém, tem consequências, e vale avaliar caso a caso.</p>

<h2>Documentos para começar</h2>
<ul>
  <li>Certidão de casamento.</li>
  <li>Documento de identidade e CPF dos dois.</li>
  <li>Pacto antenupcial, se houver.</li>
  <li>Certidão de nascimento ou documento dos filhos, se houver.</li>
  <li>Certidões dos imóveis e documentos dos demais bens, se houver.</li>
</ul>
<p>Essa é a base da lista do cartório (Resolução CNJ nº 35/2007, art. 33). Outros documentos podem ser pedidos conforme o caso.</p>

<h2>O advogado precisa ser da minha cidade?</h2>
<p>Não necessariamente. As reuniões e a troca de documentos podem ser feitas a distância, respeitadas as regras da OAB para a atuação em outros estados. O escritório Larissa Naves Advocacia fica em Belém/PA e também atende online.</p>

<h2>Resumo</h2>
<ul>
  <li><strong>Com acordo e sem filhos menores ou incapazes:</strong> cartório, inclusive por videoconferência, ou Justiça.</li>
  <li><strong>Com filhos menores ou incapazes:</strong> a Justiça precisa resolver antes as questões deles.</li>
  <li><strong>Sem acordo:</strong> Justiça, com possibilidade de atos a distância.</li>
  <li><strong>Em todos os casos:</strong> é necessária a presença de advogado ou defensor público.</li>
</ul>
''',
        leia=[("post__divorcio-conjuges-em-estados-diferentes.html", "Divórcio quando cada um mora em um estado"), ("ferramentas/checklist-documentos-divorcio.html", "Checklist de documentos do divórcio"), ("divorcio.html", "Divórcio e partilha")],
    ),
    dict(
        arquivo="post__divorcio-conjuges-em-estados-diferentes.html",
        title="Divórcio com cada um em um estado: onde entrar | Larissa Naves",
        titulo="Divórcio quando cada um mora em um estado: onde entrar com o processo",
        desc="Seu ex mora em outro estado? Veja onde o divórcio deve ser pedido, o que muda quando há filhos menores ou violência doméstica e quando dá para fazer em cartório.",
        resumo="Nem sempre o processo corre na cidade de quem pede. A lei define o lugar conforme a guarda dos filhos, o último endereço do casal e outras situações.",
        categoria="Divórcio",
        data="15 de dezembro de 2026",
        iso="2026-12-15",
        msg="Olá, Dra. Larissa! Li o artigo sobre divórcio com cônjuges em estados diferentes e gostaria de orientação sobre o meu caso.",
        corpo='''
<p>O casal se separou, cada um foi para um estado e ficou a dúvida: <strong>o divórcio é feito na minha cidade ou na dele?</strong> A resposta depende de haver filhos, de onde o casal morou por último e de haver acordo.</p>

<h2>Onde o processo deve ser aberto?</h2>
<p>O Código de Processo Civil traz as regras para o divórcio (art. 53, I):</p>
''' + tabela(["Situação", "Onde entrar com o processo"], [
            ["<strong>Há filho menor ou incapaz</strong>", "Onde mora quem tem a guarda dele."],
            ["<strong>Não há filho menor ou incapaz</strong>", "No último lugar em que o casal morou junto."],
            ["<strong>Nenhum dos dois mora mais nesse lugar</strong>", "Onde mora quem vai responder ao processo (o réu)."],
            ["<strong>Há violência doméstica e familiar</strong>", "Onde mora a vítima, nos termos da Lei Maria da Penha."],
        ]) + '''
<p>Por exemplo: um casal sem filhos morou em Belém. Depois da separação, ela foi para Goiânia e ele ficou em Belém. Em regra, o processo corre em Belém, último domicílio do casal.</p>

<h2>E se o processo for aberto no lugar errado?</h2>
<p>Quem responde ao processo pode questionar o lugar logo na defesa. Se não fizer isso no momento certo, a ação, em regra, continua onde foi proposta (CPC, art. 65). Quando há filhos menores, o interesse deles pesa, e a análise exige mais cuidado.</p>

<h2>E a pensão alimentícia?</h2>
<p>A ação de alimentos pode ser proposta onde mora <strong>quem precisa da pensão</strong> (CPC, art. 53, II), mesmo que o outro genitor esteja em outro estado.</p>

<h2>Como o outro é avisado do processo?</h2>
<p>Quem mora em outro estado precisa ser citado, ou seja, avisado oficialmente. Isso pode ser feito com a colaboração da Justiça do lugar onde a pessoa está, entre outros meios previstos em lei. Se ela não for encontrada, o processo não fica parado para sempre: depois das buscas necessárias, a lei admite, em certas situações, a citação por edital (CPC, art. 256).</p>

<h2>Se houver acordo, a distância atrapalha menos</h2>
<p>Com acordo e sem filhos menores ou incapazes, o divórcio pode ser feito em <strong>cartório</strong>. A escolha do cartório de notas é livre e não segue as regras de lugar do processo judicial (Resolução CNJ nº 35/2007, art. 1º). Para quem está longe, há três possibilidades:</p>
<ul>
  <li><strong>Escritura eletrônica</strong>, por videoconferência, pelo e-Notariado, observadas as regras sobre qual cartório pode atender.</li>
  <li><strong>Formato híbrido</strong>, em que um assina no cartório e o outro, a distância (Provimento CNJ nº 149/2023, art. 313).</li>
  <li><strong>Procuração pública</strong>, com poderes especiais, cláusulas essenciais descritas e validade de 30 dias (Resolução CNJ nº 35/2007, art. 36).</li>
</ul>
<p>Havendo filhos menores ou incapazes, o cartório só é possível depois que a Justiça resolver a guarda, a convivência e a pensão deles (art. 34, § 2º).</p>

<h2>Bens em estados diferentes</h2>
<p>O fato de os bens estarem em outro estado não impede o divórcio. A partilha pode ser feita junto ou ficar para depois (Código Civil, art. 1.581). No caso de imóvel, a divisão precisa ser levada ao cartório de registro do lugar onde ele fica.</p>

<h2>Resumo</h2>
<ul>
  <li><strong>Com filho menor ou incapaz:</strong> onde mora quem tem a guarda.</li>
  <li><strong>Sem filho menor ou incapaz:</strong> último domicílio do casal ou, se ninguém mora mais lá, o do réu.</li>
  <li><strong>Violência doméstica:</strong> domicílio da vítima.</li>
  <li><strong>Com acordo:</strong> o cartório pode evitar viagens.</li>
</ul>
''',
        leia=[("post__divorcio-online-como-funciona.html", "Divórcio online: como funciona"), ("post__divorcio-brasileiro-no-exterior.html", "Brasileiro no exterior: como se divorciar"), ("divorcio.html", "Divórcio e partilha")],
    ),
    dict(
        arquivo="post__divorcio-brasileiro-no-exterior.html",
        title="Brasileiro no exterior: como se divorciar no Brasil | Larissa Naves",
        titulo="Brasileiro no exterior: como se divorciar no Brasil",
        desc="Mora fora e precisa se divorciar no Brasil? Entenda as opções em cartório, consulado e Justiça, e o que fazer quando o divórcio já foi feito em outro país.",
        resumo="Cartório, consulado ou Justiça: veja os caminhos para quem mora fora do Brasil e o que fazer para que o divórcio feito em outro país valha aqui.",
        categoria="Divórcio",
        data="15 de dezembro de 2026",
        iso="2026-12-15",
        msg="Olá, Dra. Larissa! Moro no exterior, li o artigo sobre divórcio e gostaria de orientação sobre o meu caso.",
        corpo='''
<p>Quem mora fora e se casou no Brasil, ou registrou aqui o casamento, precisa que o divórcio <strong>também produza efeitos no Brasil</strong>. Sem isso, a pessoa pode continuar casada nos registros brasileiros, o que costuma trazer problema na hora de casar de novo, vender um imóvel ou atualizar documentos.</p>

<h2>Você ainda não se divorciou? Veja os caminhos</h2>

<h3>1. Cartório no Brasil</h3>
<p>Com acordo e sem filhos menores ou incapazes, o divórcio pode ser feito por escritura pública, com advogado ou defensor público (CPC, art. 733). Não é preciso viajar: a parte pode ser representada por <strong>procuração pública</strong> com poderes especiais e validade de 30 dias (Resolução CNJ nº 35/2007, art. 36). A escritura eletrônica, por videoconferência, também pode ser possível, se a pessoa conseguir o certificado digital aceito pelo e-Notariado e o cartório puder atender o caso.</p>
<p>Se houver filhos menores ou incapazes, o cartório só é possível depois que a Justiça resolver a guarda, a convivência e a pensão deles (art. 34, § 2º).</p>

<h3>2. Consulado brasileiro</h3>
<p>O consulado pode fazer o divórcio quando (Lei de Introdução às Normas do Direito Brasileiro, art. 18, §§ 1º e 2º):</p>
<ul>
  <li>os dois são <strong>brasileiros</strong>;</li>
  <li>há <strong>acordo</strong>, inclusive sobre bens, pensão e nome;</li>
  <li><strong>não há filhos menores ou incapazes</strong> do casal;</li>
  <li>há a assistência de <strong>advogado</strong>.</li>
</ul>
<p>Cada consulado informa os documentos e a forma de agendamento. Consulte a página oficial do seu antes de se organizar.</p>

<h3>3. Justiça brasileira</h3>
<p>É o caminho quando não há acordo. Também pode ser usado quando há acordo, inclusive se houver filhos menores. Se a Justiça do Brasil pode julgar o caso e em qual cidade, isso depende de onde cada um mora, de onde foi o casamento e de onde estão os filhos. Quem mora fora é representado pelo advogado no processo, e a lei admite atos por videoconferência (CPC, art. 236, § 3º), conforme decisão do juiz.</p>

<h2>Já se divorciou em outro país?</h2>
<p>O divórcio feito no exterior não aparece sozinho no registro brasileiro. O que fazer depende do tipo de decisão:</p>
''' + tabela(["Divórcio feito no exterior", "O que fazer no Brasil"], [
            ["<strong>Consensual e simples</strong>, que só encerra o casamento", "Averbação direta no cartório de registro civil onde está o casamento, sem passar pelo Superior Tribunal de Justiça (STJ) e sem exigência de advogado (CPC, art. 961, § 5º, e Provimento CNJ nº 149/2023, art. 464)."],
            ["<strong>Consensual com guarda, pensão ou partilha</strong>", "Homologação prévia no STJ (Provimento CNJ nº 149/2023, art. 464, § 3º)."],
            ["<strong>Sem acordo (litigioso)</strong>", "Homologação no STJ (CPC, art. 961)."],
        ]) + '''
<p>Para a averbação direta, são pedidas a cópia integral da sentença e a prova de que ela é definitiva, com <strong>tradução juramentada</strong> e <strong>apostila</strong> ou chancela consular (Provimento CNJ nº 149/2023, art. 465).</p>

<h2>Tenho bens no Brasil. Outro país pode dividir?</h2>
<p>A lei reserva à Justiça brasileira, quando o caso é judicial, a partilha de bens situados no Brasil em divórcio, mesmo que o dono seja estrangeiro ou more fora (CPC, art. 23, III). Por isso, uma decisão estrangeira sobre esses bens pode não ser suficiente. Há situações de acordo com tratamento próprio, que precisam ser analisadas.</p>

<h2>Casei no exterior e nunca registrei no Brasil</h2>
<p>O casamento de brasileiro celebrado no exterior deve ser registrado no Brasil. O Código Civil prevê o prazo de 180 dias a partir da volta de um ou de ambos ao país (art. 1.544). Em geral, esse registro é necessário antes de fazer constar o divórcio.</p>

<h2>Resumo</h2>
<ul>
  <li><strong>Com acordo e sem filhos menores ou incapazes:</strong> cartório no Brasil ou, se os dois forem brasileiros, consulado.</li>
  <li><strong>Sem acordo:</strong> Justiça.</li>
  <li><strong>Divórcio simples já feito fora:</strong> averbação direta no cartório.</li>
  <li><strong>Divórcio feito fora com guarda, pensão, partilha ou sem acordo:</strong> homologação no STJ.</li>
</ul>
<p>As regras do país onde você mora também contam. Para elas, procure um profissional habilitado nesse país.</p>
''',
        leia=[("post__divorcio-online-como-funciona.html", "Divórcio online: como funciona"), ("post__divorcio-conjuges-em-estados-diferentes.html", "Divórcio quando cada um mora em um estado"), ("divorcio.html", "Divórcio e partilha")],
    ),
    dict(
        arquivo="post__inventario-herdeiros-em-estados-diferentes.html",
        title="Inventário com herdeiros em estados diferentes | Larissa Naves",
        titulo="Inventário com herdeiros em estados diferentes: como fazer",
        desc="Herdeiros ou bens em mais de um estado? Veja onde abrir o inventário, como assinar a distância, para qual estado vai o imposto e o que fazer se faltar acordo.",
        resumo="Herdeiros espalhados pelo país podem fazer um só inventário. Entenda onde abrir, como assinar a distância e para qual estado vai o imposto.",
        categoria="Inventário",
        data="15 de dezembro de 2026",
        iso="2026-12-15",
        msg="Olá, Dra. Larissa! Li o artigo sobre inventário com herdeiros em estados diferentes e gostaria de orientação sobre o meu caso.",
        corpo='''
<p>Um irmão em Belém, outro em São Paulo, um imóvel em Goiás. Essa é a realidade de muitas famílias, e <strong>a distância, por si só, não impede o inventário</strong>. O que muda é o lugar de abrir, a forma de assinar e o estado que recebe o imposto.</p>

<h2>Onde o inventário deve ser aberto?</h2>
<p>Depende do caminho escolhido:</p>
''' + tabela(["Caminho", "Onde fazer"], [
            ["<strong>Justiça</strong>", "No último domicílio de quem faleceu, no Brasil, mesmo que a morte tenha ocorrido em outro lugar (CPC, art. 48)."],
            ["<strong>Cartório, com escritura presencial</strong>", "Em qualquer cartório de notas do país, à escolha da família (Resolução CNJ nº 35/2007, art. 1º)."],
            ["<strong>Cartório, com escritura eletrônica</strong>", "Pelo e-Notariado, com regras que limitam qual cartório pode atender, ligadas, por exemplo, ao local do imóvel ou ao domicílio (Provimento CNJ nº 149/2023, arts. 289 e 302)."],
        ]) + '''
<p>Se a pessoa falecida não tinha domicílio certo, o processo judicial corre onde estão os imóveis. Se não houver imóveis, onde estiver qualquer dos bens (CPC, art. 48, parágrafo único).</p>
<p>O endereço dos herdeiros, portanto, <strong>não é o que define</strong> o lugar do processo.</p>

<h2>Todos precisam viajar para assinar?</h2>
<p>Em regra, não. No cartório, há estas alternativas:</p>
<ul>
  <li><strong>Procuração pública</strong> com poderes especiais, para que alguém represente o herdeiro (Resolução CNJ nº 35/2007, art. 12).</li>
  <li><strong>Escritura eletrônica</strong>, com videoconferência e assinatura digital pelo e-Notariado (Provimento CNJ nº 149/2023, art. 286).</li>
  <li><strong>Formato híbrido</strong>, em que uns assinam no cartório e outros, a distância (art. 313).</li>
</ul>
<p>Na Justiça, os herdeiros são representados por advogado, e a lei admite atos por videoconferência (CPC, art. 236, § 3º), conforme decisão do juiz.</p>

<h2>Bens em estados diferentes: é um inventário para cada um?</h2>
<p>Em regra, não. Um só inventário reúne os bens situados no Brasil. Depois, o documento da partilha é levado ao registro de cada imóvel, no lugar onde ele fica. Bens no exterior seguem regras próprias e não podem entrar na escritura feita em cartório brasileiro (Resolução CNJ nº 35/2007, art. 29).</p>

<h2>Para qual estado vai o imposto?</h2>
<p>O imposto sobre herança (ITCMD, chamado de ITCD em alguns estados) pode ser devido a mais de um estado. A Constituição separa assim (art. 155, § 1º, I e II):</p>
<ul>
  <li><strong>Imóveis:</strong> o imposto é do estado onde fica cada imóvel.</li>
  <li><strong>Dinheiro, veículos, investimentos e outros bens móveis:</strong> o imposto é do estado onde a pessoa falecida morava.</li>
</ul>
<div class="destaque"><p><strong>Atenção à data do falecimento:</strong> a regra dos bens móveis mudou com a Emenda Constitucional nº 132/2023 e vale para falecimentos a partir da publicação dela, em dezembro de 2023 (art. 17). Para os anteriores, a regra era outra.</p></div>
<p>Alíquotas, isenções e prazos de pagamento variam conforme a lei de cada estado. Com bens em dois estados, pode ser preciso fazer uma declaração em cada um.</p>

<h2>Qual é o prazo?</h2>
<p>O inventário deve ser aberto em até <strong>2 meses</strong> do falecimento (CPC, art. 611). A multa pelo atraso, quando existe, vem da lei do estado. Explicamos isso no artigo sobre o <a href="post__inventario-prazo-multa-como-fazer.html">prazo do inventário</a>.</p>

<h2>Um dos herdeiros mora longe e não responde. E agora?</h2>
<p>O inventário em cartório depende do acordo de todos e da presença de advogado ou defensor público, com exigências a mais se houver herdeiro menor ou incapaz ou testamento (Resolução CNJ nº 35/2007, arts. 8º, 12-A e 12-B). Se alguém não concorda ou não responde, o caminho é a Justiça, e <strong>não é preciso esperar por ele</strong>: qualquer herdeiro pode pedir a abertura (CPC, art. 616). Os demais serão chamados ao processo.</p>

<h2>Como organizar a família a distância</h2>
<ul>
  <li>Escolham uma pessoa para reunir os documentos. Ela pode ou não ser a inventariante, que, na Justiça, é nomeada pelo juiz conforme a ordem da lei (CPC, art. 617).</li>
  <li>Façam uma lista única dos bens, com o estado onde cada um está.</li>
  <li>Guardem em uma pasta compartilhada as certidões e os documentos, com acesso só para a família e o advogado.</li>
  <li>Registrem por escrito o que for combinado.</li>
</ul>

<h2>Resumo</h2>
<ul>
  <li><strong>Na Justiça:</strong> último domicílio de quem faleceu.</li>
  <li><strong>No cartório:</strong> escolha livre na escritura presencial, com limites na eletrônica.</li>
  <li><strong>Assinatura:</strong> pode ser por procuração pública ou a distância.</li>
  <li><strong>Imposto:</strong> pode ser devido a mais de um estado.</li>
</ul>
''',
        leia=[("post__inventario-prazo-multa-como-fazer.html", "Inventário: prazo e multa"), ("ferramentas/simulador-inventario-prazo.html", "Simulador de prazo do inventário"), ("inventario.html", "Inventário em Belém")],
    ),
    # Fundamentação conferida em 15/12/2026: CPC (arts. 610, 611, 615, 616, 619, 666 e 669), Código Civil
    # (arts. 1.784, 1.791, 1.792 e 1.793) e Lei nº 6.858/1980 no Planalto; Resolução CNJ 35/2007 (com as
    # Resoluções 452/2022, 571/2024 e 695/2026) no portal do CNJ; Súmula 542 no portal do STF; multa do Pará
    # no Diário Oficial do Estado de 12/06/2019 (Lei nº 8.868/2019, que alterou o art. 18 da Lei nº 5.529/1989).
    dict(
        arquivo="post__inventario-prazo-multa-como-fazer.html",
        title="Inventário: qual é o prazo e o que acontece se atrasar | Larissa Naves",
        titulo="Inventário: qual é o prazo para abrir e o que acontece se atrasar",
        desc="O prazo para abrir o inventário é de 2 meses. Entenda de onde vem a multa, a regra do Pará, quando dá para fazer em cartório e o que fazer se o prazo passou.",
        resumo="O prazo é de 2 meses a partir do falecimento. Entenda a multa, veja quando o inventário pode ser feito em cartório e o que fazer se já atrasou.",
        categoria="Inventário",
        data="15 de dezembro de 2026",
        iso="2026-12-15",
        msg="Olá, Dra. Larissa! Li o artigo sobre o prazo do inventário e gostaria de orientação sobre o meu caso.",
        corpo='''
<p>Perder alguém já é difícil, e a burocracia chega junto com o luto. Uma das primeiras dúvidas da família é: <strong>quanto tempo temos para abrir o inventário?</strong> Neste artigo você entende o prazo, de onde vem a multa e quais são os caminhos possíveis, mesmo para quem já passou da data.</p>

<h2>Qual é o prazo para abrir o inventário?</h2>
<p>O inventário deve ser aberto em até <strong>2 meses</strong>, contados do falecimento, e terminar nos 12 meses seguintes. O juiz pode prorrogar esses prazos, por iniciativa própria ou a pedido de uma das partes (Código de Processo Civil, art. 611).</p>
<p>No cartório, o procedimento tem início com a <strong>nomeação do inventariante</strong>, que pode ser feita em uma escritura anterior à partilha (Resolução CNJ nº 35/2007, art. 11, §§ 1º e 3º). Assim, a família pode começar enquanto ainda reúne os documentos.</p>

<h2>De onde vem a multa pelo atraso?</h2>
<p>O Código de Processo Civil fixa o prazo, mas <strong>não prevê multa</strong>. Ela vem da lei de cada estado, junto com as regras do imposto sobre herança (ITCMD, chamado de ITCD no Pará). O Supremo Tribunal Federal entende que essa multa estadual não é inconstitucional (Súmula 542).</p>
<div class="destaque"><p><strong>No Pará:</strong> deixar de pedir o inventário no prazo de 2 meses pode gerar multa de <strong>300 UPF-PA</strong>, aplicada pela Fazenda estadual, mesmo que o imposto seja pago em dia (Lei Estadual nº 5.529/1989, art. 18, I, com a redação da Lei nº 8.868/2019). A UPF-PA é a unidade fiscal do estado, e o seu valor em reais é atualizado todo ano. Atrasar o imposto é outra infração, com multa própria.</p></div>
<p>Em outros estados, a multa e a forma de cálculo podem ser diferentes. Por isso, vale conferir a lei do estado competente para cobrar o imposto antes de fazer contas.</p>

<h2>Cartório ou Justiça: qual é o caminho?</h2>
<p>O inventário em cartório é feito por escritura pública e exige acordo entre os interessados. Nos dois caminhos, a presença de advogado ou defensor público é necessária. Veja quando cada um é possível:</p>
''' + tabela(["Situação da família", "Caminho possível"], [
            ["<strong>Todos maiores, capazes e de acordo</strong>", "Cartório ou Justiça, à escolha da família (CPC, art. 610, § 1º)."],
            ["<strong>Há herdeiro menor ou incapaz</strong>", "Pode ser em cartório, se ele receber a sua parte em todos os bens, na mesma proporção, e se o Ministério Público for favorável (Resolução CNJ nº 35/2007, art. 12-A)."],
            ["<strong>Há testamento</strong>", "Pode ser em cartório, com todos de acordo, depois de autorização do juiz em sentença definitiva na ação de abertura do testamento (art. 12-B). Há exceções, como o testamento que reconhece um filho."],
            ["<strong>Não há acordo entre os herdeiros</strong>", "Justiça."],
        ]) + '''
<p>As regras para herdeiro menor e para testamento foram incluídas em 2024, pela Resolução CNJ nº 571. Se você ouviu que esses casos vão sempre para a Justiça, a informação pode estar desatualizada.</p>

<h2>Não tenho dinheiro para o imposto. Posso começar?</h2>
<p>Sim. Desde a Resolução CNJ nº 695/2026, a escritura de inventário em cartório <strong>não depende mais do pagamento prévio do imposto</strong> (Resolução CNJ nº 35/2007, art. 15). O imposto continua devido, e o cartório informa a escritura ao fisco. Também é possível, em certas condições, que o inventariante seja autorizado por escritura a vender um bem da herança para pagar as despesas do inventário (art. 11-A).</p>

<h2>Passei do prazo. E agora?</h2>
<p>O atraso <strong>não impede</strong> o inventário nem faz a família perder a herança, que se transmite aos herdeiros desde o falecimento (Código Civil, art. 1.784). A escritura em cartório pode ser feita a qualquer tempo, com o recolhimento da multa, se houver (Resolução CNJ nº 35/2007, art. 31).</p>
<p>O problema é deixar para depois. Enquanto não há partilha:</p>
<ul>
  <li>os bens continuam em conjunto, como um condomínio entre os herdeiros (Código Civil, art. 1.791);</li>
  <li>o herdeiro não consegue passar o imóvel para o próprio nome;</li>
  <li>vender um bem da herança exige cuidados e, em regra, autorização do juiz ou escritura nos termos do art. 11-A.</li>
</ul>

<h2>Quem pode pedir a abertura?</h2>
<p>Não é preciso esperar por todos. O pedido cabe a quem está na posse e na administração dos bens, mas também podem fazê-lo o cônjuge ou companheiro, <strong>qualquer herdeiro</strong> e até credores, entre outros (CPC, arts. 615 e 616).</p>

<h2>Documentos para começar</h2>
<ul>
  <li>Certidão de óbito.</li>
  <li>RG e CPF da pessoa falecida e dos herdeiros.</li>
  <li>Certidões que comprovem o parentesco e certidão de casamento, com o pacto antenupcial, se houver.</li>
  <li>Certidões dos imóveis e documentos de veículos, contas e outros bens.</li>
  <li>Certidão negativa de tributos.</li>
  <li>CCIR, se houver imóvel rural.</li>
</ul>
<p>Essa é a base da lista do cartório (Resolução CNJ nº 35/2007, art. 22). Outros documentos podem ser pedidos conforme o caso.</p>

<h2>Sempre é preciso fazer inventário?</h2>
<p>Nem sempre. Valores como saldo de FGTS, PIS-PASEP e verbas trabalhistas não recebidas em vida podem ser pagos sem inventário aos dependentes habilitados na Previdência. Na falta deles, são pagos aos sucessores indicados em alvará judicial (Lei nº 6.858/1980, art. 1º, e CPC, art. 666).</p>

<h2>Resumo</h2>
<ul>
  <li><strong>Prazo:</strong> 2 meses a partir do falecimento.</li>
  <li><strong>Multa:</strong> vem da lei do estado. No Pará, 300 UPF-PA.</li>
  <li><strong>Cartório:</strong> exige acordo, e pode ser possível até com menor ou testamento.</li>
  <li><strong>Atrasou?</strong> O inventário ainda pode ser feito.</li>
</ul>
''',
        leia=[("ferramentas/simulador-inventario-prazo.html", "Simulador de prazo do inventário"), ("inventario.html", "Inventário em Belém")],
    ),
    dict(
        arquivo="post__pensao-alimenticia-2027-salario-minimo.html",
        # Os valores da tabela, da calculadora e das perguntas saem de SM_2026 e SM_2027 (topo da lista POSTS_NOVOS).
        # Quando sair o decreto de 2027: trocar SM_2027, SM_2027_PREVISAO e os textos que citam R$ 1.743 e "previsão".
        title=f"Pensão 2027: 30% do mínimo vai a R$ {brl(SM_2027 * 0.30)} (tabela completa)",
        titulo="Tabela de pensão alimentícia 2027: valores com o novo salário mínimo",
        desc="Tabela de pensão alimentícia 2027 com o salário mínimo previsto de R$ 1.743: 25% vai a R$ 435,75, 30% a R$ 522,90 e 35% a R$ 610,05. Calcule a sua grátis.",
        resumo="Quem paga ou recebe pensão em percentual do salário mínimo terá novo valor em janeiro. Veja a tabela, calcule a sua e entenda quando a mudança é automática.",
        categoria="Pensão alimentícia",
        data="6 de dezembro de 2026",
        atualizado="17 de dezembro de 2026", iso_mod="2026-12-17",
        msg="Olá, Dra. Larissa! Li o artigo sobre a pensão alimentícia em 2027 e gostaria de orientação sobre o meu caso.",
        faq=FAQ_PENSAO_2027,
        corpo=f'''
<p>Todo começo de ano, a mesma dúvida chega ao escritório: <strong>a pensão vai mudar com o novo salário mínimo?</strong> A resposta depende de como a pensão foi fixada na sentença ou no acordo. Logo abaixo está a tabela com os valores previstos para 2027 e uma calculadora para o seu percentual. Depois, você entende cada situação.</p>

<h2>Tabela de pensão alimentícia 2027</h2>
<p>Se a pensão foi fixada em percentual do salário mínimo, estes são os valores por mês em 2026 e os previstos para 2027:</p>
''' + tabela(["Pensão fixada em", f"2026<br>(R$ {brl(SM_2026, 0)})", f"2027<br>(previsão R$ {brl(SM_2027, 0)})", "A mais por mês"],
            LINHAS_PENSAO_2027, num=(1, 2, 3)) + f'''
<div class="destaque"><p><strong>Atenção:</strong> R$ 1.743,00 ainda é uma <strong>previsão</strong>. O valor oficial sai por decreto, normalmente no fim de dezembro, e pode ser um pouco diferente. Esta tabela será atualizada quando o decreto for publicado.</p></div>
{CALC_PENSAO_2027}
<h2>Qual será o salário mínimo de 2027?</h2>
<p>Em 2026 o salário mínimo é de <strong>R$ 1.621,00</strong> (Decreto nº 12.797/2025). Para 2027, o Projeto de Lei Orçamentária enviado pelo Governo Federal ao Congresso em 31 de agosto de 2026 previa R$ 1.741,00. Com a inflação (INPC) de novembro, divulgada pelo IBGE em 11 de dezembro, a projeção passou para <strong>R$ 1.743,00</strong>, um aumento de cerca de 7,5%.</p>

<h2>Pensão em percentual do salário mínimo: muda sozinha</h2>
<p>Se a pensão foi fixada como um percentual do salário mínimo (por exemplo, "30% do salário mínimo"), o valor acompanha o novo mínimo <strong>a partir do mês em que ele entra em vigor</strong>, sem precisar de nova ação. É o caso da tabela acima.</p>
<p>Quer ver também a diferença acumulada, se o valor antigo continuar sendo pago? Use a <a href="ferramentas/reajuste-pensao-salario-minimo.html">calculadora completa de reajuste da pensão</a>. Ela é informativa e não dispensa a consulta jurídica.</p>
<p>Quem paga deve ajustar o valor já no primeiro pagamento depois que o novo mínimo começar a valer. Pagar o valor antigo gera uma <strong>diferença em atraso</strong>, que pode ser cobrada depois, com correção.</p>

<h2>Pensão em percentual do salário de quem paga</h2>
<p>Quando a pensão é um percentual dos rendimentos de quem paga (por exemplo, "25% dos rendimentos líquidos, descontado em folha"), ela <strong>não acompanha o salário mínimo</strong>. O valor muda quando o salário de quem paga muda: aumento, reajuste da categoria, décimo terceiro e outras verbas, conforme o que a decisão ou o acordo prevê.</p>

<h2>Pensão em valor fixo em reais</h2>
<p>Se a pensão foi fixada em um valor em reais (por exemplo, "R$ 800,00 por mês"), ela é corrigida pelo índice previsto na decisão ou no acordo, quando houver. Se a decisão ou o acordo não disser qual é o índice, a lei ainda assim prevê a atualização por <strong>índice oficial</strong> (Código Civil, art. 1.710), e pode ser preciso um acordo ou uma decisão do juiz para definir qual usar. Para mudar o valor além da correção, é necessário novo acordo ou <strong>ação revisional</strong>.</p>

<h2>Quando cabe pedir revisão da pensão</h2>
<p>O Código Civil prevê que a pensão é fixada na proporção das necessidades de quem recebe e dos recursos de quem paga (art. 1.694, § 1º). Se a situação financeira de qualquer um dos dois mudar depois da fixação, é possível pedir ao juiz a <strong>exoneração, a redução ou o aumento</strong> da pensão, conforme o caso (art. 1.699).</p>
<p>O reajuste do salário mínimo, sozinho, não é motivo para revisão: ele já está embutido na pensão fixada em salário mínimo. A revisão cabe quando muda a realidade das partes, como perda de emprego, novo emprego com salário maior, doença ou novas despesas da criança.</p>

<h2>Resumo</h2>
<ul>
  <li><strong>Percentual do salário mínimo:</strong> muda sozinha quando o novo mínimo entra em vigor.</li>
  <li><strong>Percentual do salário de quem paga:</strong> acompanha o salário de quem paga, não o mínimo.</li>
  <li><strong>Valor fixo:</strong> a pensão é corrigida pelo índice previsto ou, se ele não constar, por índice oficial (art. 1.710). Aumento ou redução além disso depende de acordo ou revisão.</li>
  <li><strong>Mudou a situação financeira?</strong> Pode caber ação para aumentar, reduzir ou encerrar a pensão.</li>
</ul>
''',
        leia=[("ferramentas/reajuste-pensao-salario-minimo.html", "Calculadora de reajuste da pensão pelo salário mínimo"), ("pensaoalimenticia.html", "Pensão alimentícia")],
    ),
    dict(
        arquivo="post__regime-de-bens-qual-escolher.html",
        title="Regime de bens: entenda as diferenças e escolha com segurança | Larissa Naves",
        titulo="Regime de bens: entenda as diferenças e escolha com segurança",
        desc="Comunhão parcial, comunhão universal, separação de bens e participação final nos aquestos: veja o que cada regime de bens prevê, a regra dos 70 anos e como mudar de regime.",
        resumo="Comunhão parcial, universal, separação ou participação final nos aquestos? Veja em um quadro o que cada regime prevê e como mudar depois.",
        categoria="Regime de bens",
        data="6 de dezembro de 2026",
        msg="Olá, Dra. Larissa! Li o artigo sobre regime de bens e gostaria de orientação sobre o meu caso.",
        corpo=f'''
<p>O regime de bens define o que é de cada um e o que é do casal durante o casamento ou a união estável. Ele pesa no divórcio, na partilha, nas dívidas e até na herança. Mesmo assim, muitos casais só descobrem qual é o seu regime quando já existe um conflito.</p>

<h2>Se o casal não escolher nada</h2>
<p>Sem pacto antenupcial, vale a <strong>comunhão parcial de bens</strong> (Código Civil, art. 1.640), salvo nos casos de separação obrigatória, explicados abaixo. Na união estável, a regra é a mesma: sem contrato escrito entre os companheiros, aplica-se a comunhão parcial, no que couber (art. 1.725).</p>

<h2>Os regimes de bens em um quadro</h2>
''' + tabela(["Regime", "O que é do casal", "Como escolher"], [
            ["<strong>Comunhão parcial</strong> (arts. 1.658 a 1.666)", "Os bens adquiridos durante o casamento. Ficam fora, entre outros, os bens que cada um já tinha e os recebidos por doação ou herança (art. 1.659).", "É o regime automático. Não exige pacto."],
            ["<strong>Comunhão universal</strong> (arts. 1.667 a 1.671)", "Quase todos os bens, de antes e de depois do casamento, e as dívidas, com as exceções do art. 1.668.", "Pacto antenupcial por escritura pública."],
            ["<strong>Separação convencional</strong> (arts. 1.687 e 1.688)", "Cada um fica com o que é seu e administra sozinho os próprios bens. As despesas da casa são divididas na proporção dos rendimentos, salvo outro acordo.", "Pacto antenupcial por escritura pública."],
            ["<strong>Participação final nos aquestos</strong> (arts. 1.672 a 1.686)", "Durante o casamento, cada um tem o seu patrimônio. No fim, cada um tem direito à metade do que o casal adquiriu, a título oneroso, durante a união.", "Pacto antenupcial por escritura pública."],
        ]) + f'''
<p>Além dos regimes do Código Civil, o casal pode combinar regras próprias no pacto, desde que não contrariem a lei (arts. 1.639 e 1.655). É assim, por exemplo, que o casal pode definir como ficam uma empresa da família ou os rendimentos de um imóvel herdado.</p>

<h2>A separação obrigatória e a regra dos 70 anos</h2>
<p>A lei impõe a separação de bens em alguns casos (art. 1.641): para quem se casa sem observar as causas suspensivas do casamento, para quem depende de autorização judicial para casar e para a pessoa maior de 70 anos.</p>
<p>Em 2024, o Supremo Tribunal Federal decidiu que, nos casamentos e uniões estáveis de pessoa maior de 70 anos, essa separação obrigatória <strong>pode ser afastada</strong> pela vontade expressa do casal, por escritura pública (STF, ARE 1.309.642, Tema 1.236 da repercussão geral, julgado em 1º/2/2024). Ou seja: hoje quem tem mais de 70 anos também pode escolher o regime, desde que faça isso formalmente no cartório.</p>

<h2>Dá para mudar de regime depois?</h2>
<p>Sim. Quem já é casado pode mudar o regime de bens com <strong>autorização judicial</strong>, em pedido motivado assinado pelos dois, desde que as razões sejam comprovadas e fiquem ressalvados os direitos de terceiros, como credores (Código Civil, art. 1.639, § 2º, e Código de Processo Civil, art. 734). Na união estável, o casal pode fazer ou alterar o contrato escrito. Em regra, as novas regras de bens valem dali em diante e não alcançam o que veio antes, conforme decisões do Superior Tribunal de Justiça.</p>

<h2>O regime também influencia a herança</h2>
<p>O regime de bens interfere no direito do cônjuge à herança quando concorre com os filhos (Código Civil, art. 1.829, I). Por isso, a escolha do regime deve considerar também o planejamento sucessório da família, e não só o divórcio.</p>

<h2>E a reforma do Código Civil?</h2>
<p>O projeto de reforma do Código Civil (PL 4/2025) ainda está em análise no Senado. Enquanto não for aprovado e sancionado, <strong>valem as regras explicadas neste artigo</strong>.</p>
''',
        leia=[("ferramentas/simulador-regime-de-bens.html", "Simulador de regime de bens"), ("pactoantenupcial.html", "Pacto antenupcial"), ("planejamentopatrimonial.html", "Planejamento patrimonial")],
    ),
    dict(
        arquivo="post__pacto-antenupcial-o-que-e-como-fazer.html",
        title="Pacto antenupcial: o que é, quando fazer e como funciona | Larissa Naves",
        titulo="Pacto antenupcial: o que é, quando fazer e como funciona",
        desc="Entenda o pacto antenupcial: para que serve, quem deve fazer, o que pode e o que não pode constar, o passo a passo no cartório e o registro no Registro de Imóveis.",
        resumo="Para que serve, quem deve fazer, o que pode constar e o passo a passo no cartório, do pacto ao registro.",
        categoria="Pacto antenupcial",
        data="6 de dezembro de 2026",
        msg="Olá, Dra. Larissa! Li o artigo sobre pacto antenupcial e gostaria de orientação sobre o meu caso.",
        corpo=f'''
<p>O pacto antenupcial é o documento em que o casal, <strong>antes do casamento</strong>, escolhe o regime de bens e define regras sobre o patrimônio. Ele ajuda o casal a definir com clareza o que é de cada um e o que será construído a dois.</p>

<h2>Para que serve o pacto antenupcial</h2>
<p>O Código Civil permite que os noivos, antes do casamento, estipulem quanto aos seus bens o que quiserem (art. 1.639). Sem pacto, vale a <strong>comunhão parcial de bens</strong> (art. 1.640), salvo nos casos em que a lei impõe a separação obrigatória (art. 1.641). Com ele, o casal pode escolher outro regime, como a separação de bens, a comunhão universal ou a participação final nos aquestos, ou montar regras próprias.</p>

<h2>Quem deve pensar em fazer</h2>
<ul>
  <li>Quem tem <strong>empresa</strong>, participação societária ou é profissional liberal.</li>
  <li>Quem já tem <strong>imóveis, investimentos</strong> ou espera receber herança.</li>
  <li>Quem vai casar pela <strong>segunda vez</strong> e tem filhos de outra união.</li>
  <li>Casais com rendas muito diferentes ou que querem regras claras sobre bens e despesas.</li>
</ul>

<h2>O que pode e o que não pode constar</h2>
<p>O pacto pode trazer o regime escolhido e regras sobre bens, como a administração de imóveis, a situação de uma empresa ou a divisão de despesas. No regime de participação final nos aquestos, o pacto pode até permitir que cada um venda livremente os seus imóveis particulares (art. 1.656).</p>
<p>Há limites: é nula a cláusula que contrarie disposição absoluta de lei (art. 1.655), e a herança de pessoa viva não pode ser objeto de contrato (art. 426). Por isso, cada cláusula precisa ser pensada com cuidado, para não ser anulada depois.</p>

<h2>Passo a passo</h2>
''' + tabela(["Etapa", "O que acontece"], [
            ["1. Orientação jurídica", "O casal conversa com a advogada sobre o patrimônio, os planos e os riscos, e define o regime e as cláusulas."],
            ["2. Escritura pública", "O pacto é assinado no Tabelionato de Notas. Sem escritura pública, o pacto é nulo (art. 1.653)."],
            ["3. Habilitação do casamento", "A escritura é apresentada no Cartório de Registro Civil, no processo de habilitação."],
            ["4. Casamento", "O pacto só produz efeitos se o casamento acontecer (art. 1.653). O regime começa a valer na data do casamento (art. 1.639, § 1º)."],
            ["5. Registro de Imóveis", "Para valer perante terceiros, o pacto precisa ser registrado no Registro de Imóveis do domicílio do casal (art. 1.657)."],
        ]) + f'''
<div class="destaque"><p><strong>Atenção ao último passo:</strong> muitos casais param no casamento e esquecem o registro do pacto no Registro de Imóveis. Sem esse registro, o pacto não produz efeitos perante terceiros, como bancos e credores.</p></div>

<h2>E se o noivo ou a noiva for menor de idade?</h2>
<p>O pacto feito por menor só tem eficácia com a aprovação do seu representante legal, salvo nos casos de regime obrigatório de separação de bens (art. 1.654).</p>

<h2>Já estão casados ou vivem em união estável?</h2>
<p>Quem já é casado não faz mais pacto antenupcial, mas pode pedir ao juiz a <strong>mudança do regime de bens</strong> (art. 1.639, § 2º). Na união estável, o casal pode fazer um <strong>contrato de união estável</strong> com as regras sobre os bens; sem contrato escrito, vale, em regra, a comunhão parcial (art. 1.725). Em regra, as novas regras de bens valem dali em diante e não alcançam o que veio antes, conforme decisões do Superior Tribunal de Justiça.</p>
''',
        leia=[("pactoantenupcial.html", "Pacto antenupcial"), ("ferramentas/simulador-regime-de-bens.html", "Simulador de regime de bens"), ("post__regime-de-bens-qual-escolher.html", "Regime de bens: entenda as diferenças")],
    ),
]

MONOGRAMA = "assets/ln/img/monograma-dourado-transparente.svg"


def capa_post(p):
    return (f'<div class="post-capa" aria-hidden="true"><span class="cat">{e(p["categoria"])}</span>'
            f'<span class="tit">{e(p["titulo"])}</span><img class="mono" src="{MONOGRAMA}" alt="" width="44" height="44"></div>')


def pagina_post_novo(p):
    p = dict(p, og_type="article")
    url = SITE + p["arquivo"]
    mod = f'"dateModified": "{p["iso_mod"]}", ' if p.get("iso_mod") else ""
    atual = f' · Atualizado em {p["atualizado"]}' if p.get("atualizado") else ""
    p["jsonld_extra"] = f'''
<script type="application/ld+json">
{{"@context": "https://schema.org", "@type": "Article", "headline": "{e(p["titulo"])}", "datePublished": "{p.get("iso", "2026-12-06")}", {mod}"author": {{"@type": "Person", "name": "Larissa Naves", "jobTitle": "Advogada, OAB/PA 36.540"}}, "publisher": {{"@type": "Organization", "name": "Larissa Naves Advocacia", "logo": {{"@type": "ImageObject", "url": "https://larissanavesadvocacia.com.br/assets/ln/img/og-logo.jpg"}}}}, "mainEntityOfPage": "{url}"}}
</script>'''
    faq_html = ""
    if p.get("faq"):
        import json
        dados = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": r}} for q, r in p["faq"]]}
        p["jsonld_extra"] += '\n<script type="application/ld+json">\n' + json.dumps(dados, ensure_ascii=False) + '\n</script>'
        faq_html = '\n<h2>Perguntas frequentes</h2>\n' + "\n".join(
            f'<h3>{e(q)}</h3>\n<p>{e(r)}</p>' for q, r in p["faq"]) + "\n"
    p = dict(p, corpo=p["corpo"] + faq_html)
    msg = p["msg"]
    corpo = bloco_topo("Blog · " + e(p["categoria"]), e(p["titulo"]), None, msg, botao=None,
                       trilha=[("index.html", "Início"), ("blog.html", "Blog"), (None, p["categoria"])])
    leia = " · ".join(f'<a href="{h}">{e(t)}</a>' for h, t in p["leia"])
    corpo += f'''
<section class="secao">
  <div class="wrap">
    <article class="texto artigo">
      <p class="autor">Por Dra. Larissa Naves · OAB/PA 36.540</p>
      <p class="data">Publicado em {p["data"]}{atual}</p>
{p["corpo"]}
      <p class="aviso">Conteúdo informativo, que não substitui a análise do seu caso por uma advogada. Leia também: {leia}.</p>
    </article>
  </div>
</section>
'''
    corpo += bloco_cta(msg)
    salvar(p["arquivo"], montar(p, corpo))

# ---------------------------------------------------------------- 404 (caminhos absolutos)

def pagina_404():
    p = dict(arquivo="404.html", noindex=True,
             title="Página não encontrada | Dra. Larissa Naves Advocacia",
             desc="A página que você procura não existe ou foi movida. Veja os conteúdos disponíveis sobre divórcio, guarda, alimentos, inventário e planejamento patrimonial.")
    b = "/"
    links = [
        ("", "Página inicial", "Apresentação e áreas de atuação"),
        ("divorcio.html", "Divórcio", "Extrajudicial e judicial"),
        ("guardadefilhos.html", "Guarda de filhos", "Guarda compartilhada e convivência"),
        ("pensaoalimenticia.html", "Pensão alimentícia", "Fixação e revisão"),
        ("inventario.html", "Inventário", "Prazos e documentação"),
        ("planejamentopatrimonial.html", "Planejamento patrimonial", "Proteção do patrimônio familiar"),
        ("ferramentas/", "Ferramentas gratuitas", "Calculadoras e simuladores"),
        ("blog.html", "Blog", "Artigos sobre direito de família"),
    ]
    cards = "\n".join(f'      <a class="servico" href="/{h}"><h3>{t}</h3><p>{d}</p></a>' for h, t, d in links)
    corpo = bloco_topo("Erro 404", "Esta página não existe <em>ou foi movida</em>",
                       "O endereço acessado não está mais disponível. Escolha abaixo o assunto que você procura: todo o conteúdo do site continua no ar.",
                       MSG_PADRAO, botao="Falar no WhatsApp", b=b)
    corpo += f'''
<section class="secao">
  <div class="wrap">
    <div class="servicos">
{cards}
    </div>
  </div>
</section>
'''
    html_ = cabeca(p, b) + topo("404.html", b, MSG_PADRAO).replace('<a href="index.html">Início</a>', '<a href="/">Início</a>') + corpo + rodape(b, MSG_PADRAO)
    salvar("404.html", html_)


if __name__ == "__main__":
    for a in AREAS:
        pagina_area(a)
    pagina_pacto()
    pagina_divorciopa()
    for s in SERVICOS:
        pagina_servico(s)
    for antigo, novo, nome in REDIRECIONAR:
        pagina_redirecionamento(antigo, novo, nome)
    pagina_agende()
    pagina_blog()
    pagina_post()
    for p in POSTS_NOVOS:
        pagina_post_novo(p)
    pagina_404()
    pagina_privacidade()
