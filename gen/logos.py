"""Componente unico de marca: logotipo a esquerda, nome em texto ao lado.

Cada logo e um arquivo de brl/img/logos, chamado por <img>. O CSS deixa o desenho escuro no
tema claro e claro no tema escuro, sem fundo. Sem arquivo confiavel, sai so o nome.
"""

import re
from html import escape
from pathlib import Path

PASTA = Path(__file__).resolve().parent.parent / "brl" / "img" / "logos"

# o logotipo e o proprio nome escrito: o texto fica so para leitor de tela
SO_LOGOTIPO = {"nascar"}


def marca(chave, nome):
    arquivo = PASTA / (chave + ".svg")
    if not arquivo.is_file():
        return '<span class="marca marca--texto">{}</span>'.format(escape(nome))
    caixa = re.search(r'viewBox="([^"]+)"', arquivo.read_text(encoding="utf-8")).group(1)
    largura, altura = (round(float(v)) for v in caixa.split()[2:])
    classe_nome = "oculto" if chave in SO_LOGOTIPO else "marca-nome"
    return ('<span class="marca marca--{chave}">'
            '<img src="img/logos/{chave}.svg" alt="" width="{l}" height="{a}">'
            '<span class="{classe}">{nome}</span></span>').format(
                chave=chave, l=largura, a=altura, classe=classe_nome, nome=escape(nome))
