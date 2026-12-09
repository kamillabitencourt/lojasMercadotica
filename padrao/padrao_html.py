# -*- coding: utf-8 -*-
"""Cabeçalho e rodapé padrão Mercadótica para páginas em HTML estático.
Usa o mesmo site.json e o mesmo mercadotica-padrao.css dos projetos React/Next."""
import json, os, html
from datetime import date

AQUI = os.path.dirname(os.path.abspath(__file__))
SITE = json.load(open(os.path.join(AQUI, "site.json"), encoding="utf-8"))
CSS = open(os.path.join(AQUI, "mercadotica-padrao.css"), encoding="utf-8").read()
e = html.escape

_A = 'viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"'
ICON = {
    "pin": f'<svg {_A}><path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21Z"/><circle cx="12" cy="9.5" r="2.5"/></svg>',
    "loc": f'<svg {_A}><circle cx="12" cy="12" r="3.5"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3"/><circle cx="12" cy="12" r="7.5"/></svg>',
    "menu": f'<svg {_A}><path d="M4 7h16M4 12h16M4 17h16"/></svg>',
    "close": f'<svg {_A}><path d="M6 6l12 12M18 6 6 18"/></svg>',
    "phone": f'<svg {_A}><path d="M5 3h3l2 5-2.5 1.5a11 11 0 0 0 5 5L14 12l5 2v3a2 2 0 0 1-2 2A15 15 0 0 1 3 5a2 2 0 0 1 2-2Z"/></svg>',
    "whats": f'<svg {_A}><path d="M20 11.5a8 8 0 0 1-11.7 7.1L4 20l1.4-4A8 8 0 1 1 20 11.5Z"/><path d="M9 8.5c.5 2.5 2 4 4.5 5l1.2-1.1 2 .8c-.3 1.6-1.4 2.3-2.8 2.2-3.7-.4-6.4-3-6.8-6.8C7 7.2 7.8 6.2 9.3 6l.8 2L9 8.5Z"/></svg>',
    "mail": f'<svg {_A}><rect x="3" y="5.5" width="18" height="13" rx="2"/><path d="m3.5 7 8.5 6 8.5-6"/></svg>',
    "Instagram": f'<svg {_A}><rect x="3.5" y="3.5" width="17" height="17" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.2" cy="6.8" r=".6" fill="currentColor"/></svg>',
    "Facebook": f'<svg {_A}><path d="M14 8.5h2.5V5H14a3.5 3.5 0 0 0-3.5 3.5V11H8v3.5h2.5V21H14v-6.5h2.5l.5-3.5h-3V9a.5.5 0 0 1 .5-.5Z"/></svg>',
    "YouTube": f'<svg {_A}><rect x="2.5" y="5.5" width="19" height="13" rx="4"/><path d="m10 9.5 5 2.5-5 2.5z" fill="currentColor"/></svg>',
    "LinkedIn": f'<svg {_A}><rect x="3.5" y="3.5" width="17" height="17" rx="3"/><path d="M8 10.5V16M8 7.8v.1M11.5 16v-5.5M11.5 13a2.3 2.3 0 0 1 4.5 0v3"/></svg>',
}

def header(active="", cta=None, cta_icon="pin", cta_attrs=""):
    cta = cta or SITE["cta"]
    ic = ICON.get(cta_icon, "") if cta_icon else ""
    def links(cls=""):
        return "".join(
            f'<a href="{e(n["href"])}"{" aria-current=\"page\"" if n["key"] == active else ""}>{e(n["label"])}</a>'
            for n in SITE["nav"])
    return f'''<header class="mt-header">
  <div class="mt-bar" data-header-row>
    <a class="mt-logo" href="https://www.mercadotica.com/" aria-label="Mercadótica, página inicial"><img src="{e(SITE["logo"])}" alt="Mercadótica" width="104" height="40"></a>
    <nav class="mt-nav" aria-label="Sites Mercadótica">{links()}</nav>
    <a class="mt-cta" href="{e(cta["href"])}" {cta_attrs}>{ic} {e(cta["label"])}</a>
    <button type="button" class="mt-burger" aria-label="Abrir menu" aria-expanded="false" aria-controls="mt-menu">{ICON["menu"]}</button>
  </div>
  <nav id="mt-menu" class="mt-menu" aria-label="Menu">{links()}<a class="mt-menu-cta" href="{e(cta["href"])}" {cta_attrs}>{ic} {e(cta["label"])}</a></nav>
</header>'''

HEADER_JS = """<script>(function(){var h=document.querySelector('.mt-header'),b=h&&h.querySelector('.mt-burger');if(!b)return;
var ic={open:%s,close:%s};function set(o){if(o)h.setAttribute('data-open','');else h.removeAttribute('data-open');
b.setAttribute('aria-expanded',o);b.setAttribute('aria-label',o?'Fechar menu':'Abrir menu');b.innerHTML=o?ic.close:ic.open;}
b.addEventListener('click',function(){set(!h.hasAttribute('data-open'));});
h.querySelector('.mt-menu').addEventListener('click',function(ev){if(ev.target.closest('a'))set(false);});})();</script>""" % (
    json.dumps(ICON["menu"]), json.dumps(ICON["close"]))

def footer():
    s = SITE
    nav = "".join(f'<li><a href="{e(l["href"])}">{e(l["label"])}</a></li>' for l in s["footerLinks"])
    soc = "".join(f'<li><a href="{e(l["href"])}" target="_blank" rel="noopener noreferrer">{ICON[l["label"]]} {e(l["label"])}</a></li>' for l in s["social"])
    return f'''<footer class="mt-footer">
  <div class="mt-footer-grid">
    <div>
      <p class="mt-brand">MERCADÓTICA</p>
      <span class="mt-since">Desde 1991</span>
      <p class="mt-tagline">Aqui não é só ótica, é Mercadótica.<br>Um novo jeito de enxergar a vida.</p>
    </div>
    <nav aria-labelledby="mt-f-nav"><h3 id="mt-f-nav">Navegar</h3><ul>{nav}</ul></nav>
    <div><h3>Contato</h3><ul>
      <li><a href="tel:{s["phone"]["tel"]}">{ICON["phone"]} {e(s["phone"]["label"])}</a></li>
      <li><a href="https://wa.me/{s["whatsapp"]["number"]}" target="_blank" rel="noopener noreferrer">{ICON["whats"]} WhatsApp {e(s["whatsapp"]["label"])}</a></li>
      <li class="mt-email"><a href="mailto:{e(s["email"])}">{ICON["mail"]} {e(s["email"]).replace("@", "@<wbr>")}</a></li>
    </ul></div>
    <nav aria-labelledby="mt-f-siga"><h3 id="mt-f-siga">Siga</h3><ul>{soc}</ul></nav>
  </div>
  <div class="mt-legal">
    <p>{e(s["legalName"])} · CNPJ {s["cnpj"]} · © {date.today().year}</p>
    <nav aria-label="Documentos"><a href="{e(s["privacy"])}">Política de Privacidade</a><a href="{e(s["terms"])}">Termos de Uso</a></nav>
  </div>
</footer>'''
