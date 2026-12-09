# -*- coding: utf-8 -*-
"""
Gera nossas-lojas.html a partir da lista LOJAS.
Tudo é renderizado em HTML estático (bom p/ Google e p/ crawlers de IA que não rodam JS).
Edite LOJAS e rode:  python3 gerar.py
"""
import json, html, os
BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(BASE, "site")
os.makedirs(OUT, exist_ok=True)
def saida(nome): return os.path.join(OUT, nome)
from urllib.parse import quote

SITE = "https://www.mercadotica.com"
# Endereço FINAL onde esta página fica no ar (domínio ligado na Vercel).
# Canonical, sitemap, robots, llms.txt e imagem de compartilhamento usam este endereço.
ORIGEM = "https://lojas.mercadotica.com"
URL = ORIGEM + "/"
LOGO = "https://cdn.awsli.com.br/1712/1712105/logo/beba6df0a0.png"
OG_IMAGE = ORIGEM + "/og-lojas.jpg"
FRANQUIA = "https://franquia.mercadotica.com/"
WHATS = "557799724665"
TEL_CENTRAL = "(77) 3429-6068"

# Coordenadas do centro de cada cidade/bairro (só para ordenar por distância).
# A rota do GPS usa o endereço completo, então não depende disto.
COORD = {
 "Vitória da Conquista": (-14.8615, -40.8442), "Cândido Sales": (-15.6065, -41.2392),
 "Mortugaba": (-15.0225, -42.3728), "Itarantim": (-15.6597, -40.0656), "Jequié": (-13.8578, -40.0839),
 "Poções": (-14.5297, -40.3653), "Belo Campo": (-15.0336, -41.2633), "Condeúba": (-14.9022, -41.9717),
 "Tanhaçu": (-14.0219, -41.2481), "Itapetinga": (-15.2489, -40.2478), "Ituaçu": (-13.8128, -41.2969),
 "Guajeru": (-14.5469, -41.9383), "Ibicoara": (-13.4119, -41.2850), "Barra da Estiva": (-13.6256, -41.3272),
 "Brumado": (-14.2036, -41.6653), "Igaporã": (-13.7739, -42.7153), "Riacho de Santana": (-13.6089, -42.9397),
 "Caetité": (-14.0684, -42.4861), "Vitória de Santo Antão": (-8.1181, -35.2914),
 "Jaboatão dos Guararapes": (-8.1667, -34.9244), "Aracaju": (-10.9472, -37.0731),
 "Presidente Jânio Quadros": (-14.4097, -41.9689), "Piripá": (-14.9431, -41.7174), "Maetinga": (-14.6633, -41.4911),
 "Mirante": (-14.2414, -40.7717), "Itaetê": (-12.9861, -40.9731),
 "Divisa Alegre": (-15.7225, -41.3464), "Divisópolis": (-15.7239, -41.0001),
 "SP-Itaquera": (-23.5366, -46.4555), "SP-São Miguel": (-23.4983, -46.4440), "SP-Guaianases": (-23.5420, -46.4130),
}
ESTADOS = {"BA": "Bahia", "MG": "Minas Gerais", "PE": "Pernambuco", "SE": "Sergipe", "SP": "São Paulo"}
PREP = {"BA": "na Bahia", "MG": "em Minas Gerais", "PE": "em Pernambuco", "SE": "em Sergipe", "SP": "em São Paulo"}

def loja(cod, cidade, uf, nome, endereco, bairro, cep, telefone, whatsapp="", rota="", coord=None, horario="", instagram=""):
    lat, lng = COORD[coord or cidade]
    return dict(id=cod.lower(), cod=cod, cidade=cidade, uf=uf, nome=nome, endereco=endereco, bairro=bairro,
                cep=cep, telefone=telefone, whatsapp=whatsapp, rota=rota, horario=horario, instagram=instagram,
                lat=lat, lng=lng, exato=False)

# Fonte: DADOS_CADASTRAIS_FRANQUEADOS_2026.pdf (só dados públicos da loja: endereço e telefone)
# whatsapp: celular da loja no cadastro (confirmar se é WhatsApp). Vazio = WhatsApp central.
LOJAS = [
 # Vitória da Conquista
 loja("MT02","Vitória da Conquista","BA","São Vicente","Av. Crescêncio Silveira, 36","São Vicente","45000-190","(77) 3424-6488"),
 loja("MT03","Vitória da Conquista","BA","Bairro Brasil","Av. Ilhéus, 2478","Brasil","45025-080","(77) 3427-5716"),
 loja("MT10","Vitória da Conquista","BA","Recreio – Av. Otávio Santos","Av. Otávio Santos, 486, Loja A","Recreio","45020-750","(77) 98828-1141","5577988281141"),
 loja("MT18","Vitória da Conquista","BA","Centro – Rua Góes Calmon","Rua Góes Calmon, 160","Centro","45000-400","(77) 3421-6819"),
 loja("MT28","Vitória da Conquista","BA","Sumaré – Rua Nilo Peçanha","Rua Nilo Peçanha, 126","Centro","45000-730","(77) 3017-0145"),
 loja("MT31","Vitória da Conquista","BA","Patagônia","Av. Frei Benjamin, 185, Letra A","Patagônia","45065-000","(77) 3424-3167"),
 loja("MT26","Vitória da Conquista","BA","Shopping Conquista Sul","Av. Juracy Magalhães, 3340, Loja 1048, Shopping Conquista Sul","Felícia","45055-900","(77) 3427-8822", rota="Shopping Conquista Sul, Av. Juracy Magalhães, 3340, Vitória da Conquista - BA"),
 # Demais cidades da Bahia
 loja("MT40","Brumado","BA","Brumado","Praça Armindo Azevedo, 450","Centro","46100-135","(77) 3261-7909"),
 loja("MT43","Caetité","BA","Caetité","Av. Dr. Woquitom Fernandes Teixeira, 45","Centro","46400-000","(77) 99864-4677","5577998644677"),
 loja("MT04","Cândido Sales","BA","Cândido Sales","Av. Rio Branco, 127","Centro","45157-000","(77) 3438-1176"),
 loja("MT15","Condeúba","BA","Condeúba","Rua Martinho Moreira, 60","Centro","46200-000","(77) 3445-2197"),
 loja("MT27","Guajeru","BA","Guajeru","Av. João da Silva Coutinho, s/n","Centro","46205-000","(77) 3427-5716", rota="Avenida João da Silva Coutinho, Centro, Guajeru - BA"),
 loja("MT29","Ibicoara","BA","Ibicoara","Av. Nathan Aguiar, 274","Centro","46760-000","(77) 99989-8532","5577999898532"),
 loja("MT32","Ibicoara","BA","Distrito de Cascavel","Rua Itamar Magalhães, 59","Cascavel","46760-000","(77) 99959-8532","5577999598532", rota="Rua Itamar Magalhães, 59, Cascavel, Ibicoara - BA"),
 loja("MT41","Igaporã","BA","Igaporã","Praça Bernardo de Brito, s/n","Centro","46490-000","(77) 99211-5553","5577992115553", rota="Praça Bernardo de Brito, Centro, Igaporã - BA"),
 loja("MT06","Itarantim","BA","Itarantim","Av. Rui Barbosa, 286","Centro","45780-000","(77) 98147-3715","5577981473715", instagram="mercadoticaitarantim"),
 loja("MT19","Itapetinga","BA","Rua João Pessoa","Rua João Pessoa, 49","Centro","45700-000","(77) 3261-4853"),
 loja("MT20","Itapetinga","BA","Praça Augusto de Carvalho","Praça Augusto de Carvalho, 66","Centro","45700-000","(77) 3261-5089"),
 loja("MT23","Ituaçu","BA","Ituaçu","Rua João Batista Souza, 55","Centro","46640-000","(77) 3427-5716"),
 loja("MT08","Jequié","BA","Av. Rio Branco","Av. Rio Branco, 668","Centro","45200-011","(77) 99963-2097","5577999632097"),
 loja("MT14","Jequié","BA","Praça Ruy Barbosa","Praça Ruy Barbosa, 14","Centro","45200-250","(73) 3525-6424"),
 loja("MT30","Barra da Estiva","BA","Barra da Estiva","Rua Dr. João Moisés de Oliveira, 2149A","Centro","46650-000","(77) 3450-1176"),
 loja("MT13","Belo Campo","BA","Belo Campo","Praça 15 de Novembro, 96","Centro","45160-970","(77) 3437-2698"),
 loja("MT05","Mortugaba","BA","Mortugaba","Rua Israel Silva, 45","Centro","46290-000","(77) 98814-6532","5577988146532"),
 loja("MT09","Poções","BA","Poções","Tv. Coronel Raimundo Pereira Magalhães, 364","Centro","45260-121","(77) 98123-1515","5577981231515"),
 loja("MT42","Riacho de Santana","BA","Riacho de Santana","Rua Guilherme de Castro, 382","Centro","46470-000","(77) 99117-6405","5577991176405"),
 loja("MT17","Tanhaçu","BA","Tanhaçu","Praça Deputado Luiz Eduardo Magalhães, 762","Centro","46600-000","(77) 3427-5716"),
 loja("MT45","Presidente Jânio Quadros","BA","Presidente Jânio Quadros","Av. Antônio Carlos Magalhães, s/n","Centro","","(77) 3427-5716","5577988804002", instagram="mercadotica_janioquadrosba"),
 loja("MT46","Piripá","BA","Piripá","Rua Oliveira Brito, 85","Centro","","(77) 3427-5716","5577988804003", instagram="mercadoticapiripa"),
 loja("MT48","Maetinga","BA","Maetinga","Rua Domingos Vieira, 23","Centro","","(77) 3427-5716","5577988804001", instagram="mercadotica_maetinga"),
 loja("MT50","Itaetê","BA","Itaetê","Av. Dr. Inocêncio Monteiro de Souza, 66","Centro","","(75) 99173-4972","5575991734972", instagram="mercadotica_chapada"),
 # TODO: Mirante ainda sem endereço (a rota busca a Mercadótica na cidade)
 loja("MT49","Mirante","BA","Mirante","","","","", rota="Óticas Mercadótica, Mirante - BA"),
 # Minas Gerais
 loja("MT51","Divisa Alegre","MG","Divisa Alegre","Av. João Meira dos Santos, 1807","Centro","39995-000","(33) 98708-4235","557734381176", instagram="mercadotica_divisaalegre"),
 loja("MT52","Divisópolis","MG","Divisópolis","Av. Alberto Vicente Pereira, 758","Centro","","(77) 3438-1176","557734381176", instagram="mercadotica_divisopolis"),
 # Pernambuco
 loja("MT22","Jaboatão dos Guararapes","PE","Prazeres","Av. Barreto de Menezes, 265","Prazeres","54330-000","(81) 3476-9897"),
 loja("MT12","Vitória de Santo Antão","PE","Rua André Vidal de Negreiros","Rua André Vidal de Negreiros, 51","Matriz","55602-110","(81) 3526-1487"),
 loja("MT25","Vitória de Santo Antão","PE","Rua Dr. Aluísio de Melo Xavier","Rua Dr. Aluísio de Melo Xavier, 37, Sala 1","Matriz","55602-068","(81) 3523-4499"),
 # Sergipe
 loja("MT44","Aracaju","SE","Centro","Rua Capela, 311","Centro","49010-370","(79) 3303-3151"),
 loja("MT39","Aracaju","SE","Siqueira Campos","Rua Rio Grande do Sul, 296, Loja A","Siqueira Campos","49075-510","(79) 99978-9962","5579999789962"),
 # São Paulo
 loja("MT24","São Paulo","SP","Itaquera","Rua Américo Salvador Novelli, 435","Itaquera","08210-090","(11) 2071-3265", coord="SP-Itaquera"),
 loja("MT37","São Paulo","SP","São Miguel Paulista","Praça Padre Aleixo Monteiro Mafra, 181","São Miguel Paulista","08011-010","(11) 2058-0134","5511947243023", coord="SP-São Miguel"),
 loja("MT38","São Paulo","SP","Guaianases – Vila Lourdes","Rua Doutor Meira Pena, 14","Vila Lourdes","08410-080","(11) 96703-5292","5511967035292", coord="SP-Guaianases"),
]

e = html.escape
import unicodedata
def chave(c):
    n = unicodedata.normalize("NFD", c).encode("ascii", "ignore").decode().lower()
    return (0 if c == "Vitória da Conquista" else 1, n)

def destino(l):
    if l["rota"]: return l["rota"]
    return f'{l["endereco"]}, {l["bairro"]}, {l["cidade"]} - {l["uf"]}, {l["cep"]}'

def links(l):
    q = quote(destino(l))
    return dict(
        gmaps=f"https://www.google.com/maps/dir/?api=1&destination={q}",
        waze=f"https://waze.com/ul?q={q}&navigate=yes",
        apple=f"https://maps.apple.com/?daddr={q}",
        embed=f"https://maps.google.com/maps?q={q}&z=15&output=embed",
        place=f"https://www.google.com/maps/search/?api=1&query={q}",
    )

def wa(l):
    num = l["whatsapp"] or WHATS
    msg = f"Olá! Vi o site e quero falar com a Mercadótica {l['nome']} ({l['cidade']}-{l['uf']})."
    return f"https://wa.me/{num}?text={quote(msg)}"

def linha_endereco(l):
    return f'{l["endereco"]}, {l["bairro"]}'

# ---------- ícones ----------
I = {
 "ig": '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3.5" y="3.5" width="17" height="17" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.2" cy="6.8" r=".6" fill="currentColor"/></svg>',
 "navf": '<svg class="ico" viewBox="0 0 24 24" aria-hidden="true"><path d="M3 11 21 3l-8 18-2-8-8-2Z"/></svg>',
 "chev": '<svg class="chev" viewBox="0 0 24 24" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg>',
 "lock": '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="5" y="10.5" width="14" height="10" rx="2"/><path d="M8 10.5V8a4 4 0 0 1 8 0v2.5"/></svg>',
 "pin": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21Z"/><circle cx="12" cy="9.5" r="2.5"/></svg>',
 "nav": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 11 21 3l-8 18-2-8-8-2Z"/></svg>',
 "wa": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20.5 3.5A11 11 0 0 0 3.2 16.8L2 22l5.3-1.2A11 11 0 0 0 20.5 3.5Zm-8.5 17a9 9 0 0 1-4.6-1.3l-.3-.2-3.1.7.7-3-.2-.3A9 9 0 1 1 12 20.5Zm5-6.7c-.3-.1-1.6-.8-1.9-.9s-.4-.1-.6.1-.7.9-.9 1-.3.2-.6.1a7.4 7.4 0 0 1-3.6-3.2c-.3-.5.3-.4.8-1.4a.5.5 0 0 0 0-.5l-.9-2c-.2-.5-.5-.5-.6-.5h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.6 4c1.7.7 2.3.8 3.2.7a2.7 2.7 0 0 0 1.8-1.3 2.2 2.2 0 0 0 .1-1.3c0-.1-.2-.2-.5-.3Z"/></svg>',
 "loc": '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="3.5"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3"/><circle cx="12" cy="12" r="7.5"/></svg>',
 "search": '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="6.5"/><path d="m20 20-4.2-4.2"/></svg>',
 "phone": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 3h3l2 5-2.5 1.5a11 11 0 0 0 5 5L14 12l5 2v3a2 2 0 0 1-2 2A15 15 0 0 1 3 5a2 2 0 0 1 2-2Z"/></svg>',
 "clock": '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="8.5"/><path d="M12 7.5V12l3 2"/></svg>',
}

# ---------- cards ----------
def nome_loja(l):
    return "Mercadótica " + (l["nome"] if l["nome"] != l["cidade"] else l["cidade"])

APPS = [("gmaps", "Google Maps", "#1a73e8"), ("waze", "Waze", "#05c8f7"), ("apple", "Apple Maps", "#1c1c1e")]
PIN_BRANCO = '<svg viewBox="0 0 24 24" aria-hidden="true" style="width:15px;height:15px"><path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21Z"/><circle cx="12" cy="9.5" r="2.5"/></svg>'

def endereco_html(l):
    if not l["endereco"]:
        return f'<p class="addr">{e(l["cidade"])}-{l["uf"]}</p>'
    cep = f'<span class="cep">, CEP <span>{l["cep"]}</span></span>' if l["cep"] else ""
    return f'<p class="addr"><span>{e(l["endereco"])}</span>, {e(l["bairro"])}, <span>{e(l["cidade"])}</span>-<span>{l["uf"]}</span>{cep}</p>'

def card(l, idx):
    k = links(l)
    busca = f'{l["nome"]} {l["cidade"]} {l["bairro"]} {l["endereco"]} {ESTADOS[l["uf"]]} {l["uf"]} {l["cep"]} {l["cep"].replace("-", "")}'
    tel = "".join(c for c in l["telefone"] if c.isdigit())
    menu = "".join(
        f'<a href="{e(k[key])}" target="_blank" rel="noopener" data-track="rota_{key}"><span class="app-dot" style="background:{cor}">{PIN_BRANCO}</span><span>{rot}</span></a>'
        for key, rot, cor in APPS)
    return f'''
      <li class="store" id="{l["id"]}" data-idx="{idx}" data-uf="{l["uf"]}" data-city="{e(l["cidade"])}" data-name="{e(nome_loja(l))}"
          data-search="{e(busca)}" data-lat="{l["lat"]}" data-lng="{l["lng"]}" data-exact="{1 if l["exato"] else 0}" data-embed="{e(k["embed"])}">
        <article class="card">
          <div class="card-top"><span class="card-city">{e(l["cidade"])}, {l["uf"]}</span><span class="dist" hidden></span></div>
          <h3><button class="store-hit" type="button">{e(nome_loja(l))}</button></h3>
          {endereco_html(l)}
          {f'<a class="tel" href="tel:+55{tel}" data-track="ligar">{I["phone"]}{e(l["telefone"])}</a>' if tel else ''}
          {f'<a class="tel ig" href="https://www.instagram.com/{l["instagram"]}/" target="_blank" rel="noopener" data-track="instagram">{I["ig"]}@{e(l["instagram"])}</a>' if l["instagram"] else ''}
          <div class="actions">
            <details class="go">
              <summary class="btn btn-go">{I["navf"]}Como chegar{I["chev"]}</summary>
              <div class="go-menu" role="menu" aria-label="Abrir rota no aplicativo">{menu}</div>
            </details>
            <a class="btn btn-wa" href="{e(wa(l))}" target="_blank" rel="noopener" data-track="whatsapp">{I["wa"]}WhatsApp</a>
          </div>
        </article>
      </li>'''

cards = "".join(card(l, i) for i, l in enumerate(LOJAS))

def cidades_de(uf):
    cs = {}
    for l in LOJAS:
        if l["uf"] == uf: cs[l["cidade"]] = cs.get(l["cidade"], 0) + 1
    return sorted(cs.items(), key=lambda kv: chave(kv[0]))

uf_opts = "".join(f'<option value="{uf}">{nome}</option>' for uf, nome in ESTADOS.items())
city_json = json.dumps({uf: cidades_de(uf) for uf in ESTADOS}, ensure_ascii=False)
city_index = ""
for uf, nome in ESTADOS.items():
    city_index += f'''
        <div><h3>{nome}</h3><ul>''' + "".join(
        f'<li><a href="#lojas" data-go-city="{e(c)}" data-uf="{uf}">{e(c)} <span>{n} {"loja" if n == 1 else "lojas"}</span></a></li>'
        for c, n in cidades_de(uf)) + "</ul></div>"

# ---------- dados estruturados ----------
N = len(LOJAS)
NC = len({(l["cidade"], l["uf"]) for l in LOJAS})
def junta(xs): return ", ".join(xs[:-1]) + " e " + xs[-1] if len(xs) > 1 else xs[0]
lista_cidades = junta(list(ESTADOS.values()))
lista_prep = "na Bahia, em Minas Gerais, Pernambuco, Sergipe e São Paulo"
por_estado = []
for uf, nome in ESTADOS.items():
    cs = []
    for l in LOJAS:
        if l["uf"] == uf and l["cidade"] not in cs: cs.append(l["cidade"])
    por_estado.append(f"{nome}: {junta(sorted(cs, key=chave))}")

faq = [
 ("Onde ficam as lojas da Mercadótica?",
  f"A Mercadótica tem {N} lojas em {NC} cidades de {len(ESTADOS)} estados. " + ". ".join(por_estado) + f". Vitória da Conquista, onde a rede nasceu em 1991, concentra {sum(1 for l in LOJAS if l['cidade']=='Vitória da Conquista')} unidades."),
 ("Como chegar à loja mais próxima?",
  "Toque em “Usar minha localização” para ordenar as lojas da mais próxima para a mais distante. Depois toque em “Como chegar” para abrir a rota no Google Maps, ou escolha Waze ou Apple Maps."),
 ("Posso falar com a loja antes de ir?",
  f"Sim. Cada loja mostra o telefone e tem um botão de WhatsApp que já abre a conversa dizendo qual unidade você procura. O atendimento central também atende pelo telefone {TEL_CENTRAL}."),
 ("A Mercadótica faz óculos de grau nas lojas?",
  "Sim. As lojas vendem armações, lentes de grau, lentes de contato e óculos de sol, e montam os óculos a partir da sua receita."),
 ("A Mercadótica tem franquia?",
  "Sim. A Mercadótica foi a primeira franquia de ótica da Bahia. Para abrir uma unidade, acesse franquia.mercadotica.com, onde estão os modelos, o investimento e o cadastro."),
]

org = {
 "@type": "Organization", "@id": SITE + "/#org", "name": "Óticas Mercadótica",
 "legalName": "Mercadótica Comércio de Óculos Ltda.", "url": SITE + "/", "logo": LOGO,
 "foundingDate": "1991", "foundingLocation": "Vitória da Conquista, BA",
 "award": [f"Selo de Excelência em Franchising ABF {a}" for a in range(2022, 2027)],
 "slogan": "Aqui não é só ótica, é Mercadótica.",
 "sameAs": ["https://instagram.com/mercadotica", "https://facebook.com/mercadotica",
            "https://www.youtube.com/@oticasmercadotica6511", "https://www.linkedin.com/company/mercadotica",
            "https://blog.mercadotica.com", FRANQUIA],
 "contactPoint": [{"@type": "ContactPoint", "telephone": "+55-77-3429-6068", "contactType": "customer service",
                   "areaServed": "BR", "availableLanguage": "pt-BR"},
                  {"@type": "ContactPoint", "telephone": "+55-77-99972-4665", "contactType": "sales",
                   "areaServed": "BR", "availableLanguage": "pt-BR"}],
}

def ld_loja(l):
    addr = {"@type": "PostalAddress", "addressLocality": l["cidade"], "addressRegion": l["uf"], "addressCountry": "BR"}
    if l["endereco"]: addr["streetAddress"] = l["endereco"]
    if l["cep"]: addr["postalCode"] = l["cep"]
    tel = "".join(c for c in l["telefone"] if c.isdigit())
    d = {"@type": "Optician", "@id": f"{URL}#{l['id']}", "name": f"Óticas Mercadótica {l['nome']} – {l['cidade']}",
         "url": f"{URL}#{l['id']}", "image": OG_IMAGE, "priceRange": "$$", "areaServed": l["cidade"], "address": addr, "hasMap": links(l)["place"],
         "parentOrganization": {"@id": SITE + "/#org"}}
    if l["instagram"]: d["sameAs"] = [f"https://www.instagram.com/{l['instagram']}/"]
    if tel: d["telephone"] = f"+55 {tel[:2]} {tel[2:-4]}-{tel[-4:]}"
    if l["horario"]:
        d["openingHours"] = [h.strip() for h in l["horario"].split(",")]
    if l["exato"]:
        d["geo"] = {"@type": "GeoCoordinates", "latitude": l["lat"], "longitude": l["lng"]}
    return d

graph = {
 "@context": "https://schema.org",
 "@graph": [
   org,
   {"@type": "WebPage", "@id": URL, "url": URL, "name": "Nossas Lojas | Óticas Mercadótica",
    "description": f"Endereços e telefones das {N} lojas Mercadótica {lista_prep}, com rota pelo GPS e WhatsApp de cada unidade.",
    "inLanguage": "pt-BR", "primaryImageOfPage": OG_IMAGE, "isPartOf": {"@type": "WebSite", "url": SITE + "/", "name": "Óticas Mercadótica"},
    "about": {"@id": SITE + "/#org"}, "mainEntity": {"@id": URL + "#lojas"},
    "breadcrumb": {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Mercadótica", "item": SITE + "/"},
        {"@type": "ListItem", "position": 2, "name": "Nossas Lojas", "item": URL}]}},
   {"@type": "ItemList", "@id": URL + "#lojas", "name": "Lojas Óticas Mercadótica", "numberOfItems": N,
    "itemListElement": [{"@type": "ListItem", "position": i + 1, "item": ld_loja(l)} for i, l in enumerate(LOJAS)]},
   {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q,
       "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]},
 ]
}

faq_html = "".join(f'''
        <details>
          <summary>{e(q)}</summary>
          <p>{e(a)}</p>
        </details>''' for q, a in faq)

first = LOJAS[0]
desc = f"Encontre a Mercadótica mais perto de você: {N} lojas {lista_prep}. Veja endereço e telefone, trace a rota no GPS e fale com a loja pelo WhatsApp."

from parts import HEAD, ABOUT, CSS_ABOUT
import sys; sys.path.insert(0, os.path.join(BASE, "padrao"))
import padrao_html as PADRAO
TPL = HEAD + open(os.path.join(BASE, "corpo.html"), encoding="utf-8").read()
MT_HEADER = PADRAO.header(active="lojas", cta={"label": "Usar minha localização", "href": "#lojas"}, cta_icon="loc", cta_attrs="data-locate")
TPL = (TPL.replace("{{CSS_ABOUT}}", CSS_ABOUT).replace("{{MT_CSS}}", PADRAO.CSS).replace("{{ABOUT}}", ABOUT)
          .replace("{{FOOTER}}", PADRAO.footer()).replace("{{MT_HEADER}}", MT_HEADER).replace("{{MT_HEADER_JS}}", PADRAO.HEADER_JS))
rep = {
 "{{DESC}}": e(desc), "{{URL}}": URL, "{{LOGO}}": LOGO, "{{OG_IMAGE}}": OG_IMAGE,
 "{{JSONLD}}": json.dumps(graph, ensure_ascii=False, indent=1).replace("</", "<\\/"),
 "{{N}}": str(N), "{{NC}}": str(NC), "{{NE}}": str(len(ESTADOS)), "{{CIDADES}}": e(lista_cidades),
 "{{CARDS}}": cards, "{{UF_OPTS}}": uf_opts, "{{CITY_JSON}}": city_json, "{{CITY_INDEX}}": city_index,
 "{{FAQ}}": faq_html, "{{EMBED0}}": e(links(LOJAS[0])["embed"]),
 "{{I_SEARCH}}": I["search"], "{{I_LOC}}": I["loc"], "{{I_WA}}": I["wa"], "{{I_LOCK}}": I["lock"], "{{I_PIN}}": I["pin"],
 "{{WA_GERAL}}": "https://wa.me/" + WHATS + "?text=" + quote("Olá! Quero saber qual loja Mercadótica fica mais perto de mim."),
}
out = TPL
for k_, v_ in rep.items(): out = out.replace(k_, v_)
open(saida("index.html"), "w", encoding="utf-8").write(out)
print("ok", N, "lojas")

# ---------- robots.txt, sitemap.xml, llms.txt ----------
from datetime import date
open(saida("robots.txt"), "w", encoding="utf-8").write(f"""User-agent: *
Allow: /

# Buscadores, anúncios e assistentes de IA: acesso liberado
User-agent: Googlebot
User-agent: AdsBot-Google
User-agent: Bingbot
User-agent: facebookexternalhit
User-agent: OAI-SearchBot
User-agent: ChatGPT-User
User-agent: GPTBot
User-agent: PerplexityBot
User-agent: ClaudeBot
User-agent: Claude-SearchBot
User-agent: Google-Extended
Allow: /

Sitemap: {ORIGEM}/sitemap.xml
""")
open(saida("sitemap.xml"), "w", encoding="utf-8").write(f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url><loc>{URL}</loc><lastmod>{date.today().isoformat()}</lastmod><changefreq>monthly</changefreq><priority>0.8</priority></url>
</urlset>
""")
L = [f"# Óticas Mercadótica", "",
     f"> Rede de óticas fundada em 1991 em Vitória da Conquista (BA), primeira franquia de ótica da Bahia. "
     f"{N} lojas em {NC} cidades {lista_prep}. Vende óculos de grau, lentes de contato e óculos de sol.", "",
     "## Links principais", "",
     f"- [Nossas lojas]({URL}): endereço, telefone, WhatsApp e rota no GPS de cada loja",
     f"- [Site e loja online]({SITE}/)",
     f"- [Seja um franqueado]({FRANQUIA}): modelos Smart e Standard, investimento e cadastro",
     "- [Blog](https://blog.mercadotica.com)",
     f"- Atendimento central: telefone {TEL_CENTRAL}, WhatsApp (77) 99972-4665, contato@oticasmercadotica.com.br", ""]
for uf, nome in ESTADOS.items():
    L += [f"## Lojas {PREP[uf]}", ""]
    for c, _n in cidades_de(uf):
        for l in [x for x in LOJAS if x["uf"] == uf and x["cidade"] == c]:
            if l["endereco"]:
                L.append(f"- {nome_loja(l)} ({l['cidade']}-{uf}): {l['endereco']}, {l['bairro']}, CEP {l['cep']}. Telefone {l['telefone']}. [Rota]({links(l)['place']})")
            else:
                L.append(f"- {nome_loja(l)} ({l['cidade']}-{uf}). [Rota]({links(l)['place']})")
    L.append("")
L += ["## Perguntas frequentes", ""]
for q, a_ in faq:
    L += [f"### {q}", "", a_, ""]
open(saida("llms.txt"), "w", encoding="utf-8").write("\n".join(L))
print("robots.txt, sitemap.xml e llms.txt gerados")
