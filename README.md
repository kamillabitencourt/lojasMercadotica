# Mercadótica – Nossas Lojas

Página de lojas com localização, rota no GPS e WhatsApp de cada unidade.

## Estrutura

- `gerar.py` – dados das lojas (endereço, telefone, WhatsApp, horário) e geração da página
- `corpo.html` – layout, estilos e JavaScript da página
- `parts.py` – cabeçalho (SEO), FAQ e rodapé
- `site/` – o que vai para o ar (a Vercel publica só esta pasta; a página é `site/index.html`)

## Editar uma loja

1. Altere a linha da loja em `gerar.py`
2. Rode `python3 gerar.py`
3. Faça commit de tudo, inclusive da pasta `site/`

## Vercel

Settings → Build & Deployment:
- Framework Preset: Other
- Root Directory: `site`
- Build Command: vazio
- Output Directory: vazio
