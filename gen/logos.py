"""Componente unico de marca: logotipo a esquerda, nome em texto ao lado.

Cada arquivo de brl/img/logos entra uma vez por pagina (sprite) e e reutilizado
com <use>. O desenho assume a cor do texto, entao fica escuro no tema claro e
claro no tema escuro, sem fundo. Sem arquivo confiavel, sai so o nome.
"""

import itertools
import re
from html import escape
from pathlib import Path

PASTA = Path(__file__).resolve().parent.parent / "brl" / "img" / "logos"

# arquivos em que o simbolo vem junto com o nome escrito: ao lado do texto
# aparece so o simbolo, recortado pela viewBox, sem alterar o desenho
SIMBOLO = {
    "honda": "0 0 2201 1790",
    "toyota": "0 0 66 41.55",
    "dodge": "185 0 47 40.6",
    "assetto-corsa": "0 0 362 280",
}
# o logotipo e o proprio nome escrito: o texto fica so para leitor de tela
SO_LOGOTIPO = {"nascar"}

_ids = itertools.count(1)


def svg_embutido(arquivo):
    """SVG de uma cor embutido na pagina: assume a cor do texto (clara no escuro, escura no claro)
    e funciona tambem abrindo o site direto da pasta, onde mascaras em arquivo sao bloqueadas."""
    texto = arquivo.read_text(encoding="utf-8").strip()
    abre, miolo = texto.split(">", 1)
    miolo = miolo.rsplit("</svg>", 1)[0]
    caixa = re.search(r'viewBox="([^"]+)"', abre).group(1)
    largura, altura = caixa.split()[2:]
    if miolo.startswith("<image"):
        # logo ou tracado que so existe em pixels: a imagem vira mascara de um retangulo colorido
        miolo = ('<mask id="m-img" style="mask-type:alpha" maskUnits="userSpaceOnUse" x="0" y="0" '
                 'width="{0}" height="{1}">{2}</mask><rect width="{0}" height="{1}" fill="#000" mask="url(#m-img)"/>'
                 ).format(largura, altura, miolo)
    corte = miolo.find("</mask>") + len("</mask>") if "</mask>" in miolo else 0
    pintado = miolo[corte:].replace('fill="#000"', 'fill="currentColor"').replace('stroke="#000"', 'stroke="currentColor"')
    miolo = miolo[:corte] + pintado
    # o mesmo desenho pode se repetir na pagina: cada copia ganha o seu id
    for antigo in re.findall(r'<mask id="([^"]+)"', miolo):
        novo = "{}-{}".format(antigo, next(_ids))
        miolo = miolo.replace('id="{}"'.format(antigo), 'id="{}"'.format(novo)).replace(
            "url(#{})".format(antigo), "url(#{})".format(novo))
    return '<svg viewBox="{}" style="aspect-ratio:{}/{}" aria-hidden="true" focusable="false">{}</svg>'.format(
        caixa, largura, altura, miolo)


def _partes(chave):
    """(viewBox do arquivo, desenho)."""
    svg = svg_embutido(PASTA / (chave + ".svg"))
    caixa = re.search(r'viewBox="([^"]+)"', svg).group(1)
    return caixa, svg.split(">", 1)[1].rsplit("</svg>", 1)[0]


def marca(chave, nome):
    arquivo = PASTA / (chave + ".svg")
    if not arquivo.is_file():
        return '<span class="marca marca--texto">{}</span>'.format(escape(nome))
    caixa = SIMBOLO.get(chave) or _partes(chave)[0]
    largura, altura = caixa.split()[2:]
    classe_nome = "oculto" if chave in SO_LOGOTIPO else "marca-nome"
    return ('<span class="marca marca--{chave}">'
            '<svg viewBox="{caixa}" style="aspect-ratio:{l}/{a}" aria-hidden="true" focusable="false">'
            '<use href="#lg-{chave}"/></svg>'
            '<span class="{classe}">{nome}</span></span>').format(
                chave=chave, caixa=caixa, l=largura, a=altura, classe=classe_nome, nome=escape(nome))


def sprite(html):
    """Desenhos usados na pagina, uma copia de cada."""
    chaves = sorted(set(re.findall(r'<use href="#lg-([a-z-]+)"', html)))
    if not chaves:
        return ""
    desenhos = "".join('<g id="lg-{}">{}</g>'.format(c, _partes(c)[1]) for c in chaves)
    return ('<svg class="marca-sprite" width="0" height="0" aria-hidden="true" focusable="false">'
            '<defs>{}</defs></svg>').format(desenhos)
