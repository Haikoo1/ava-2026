"""Icones da BRL, desenhados para o projeto.

Grade 24x24, so contorno, mesma espessura, pontas e cantos arredondados.
A cor vem de currentColor; o tamanho e ajustado pelo style.css (.icone).
Sao decorativos (aria-hidden): o texto ao lado precisa dizer tudo sozinho.

Uso: icone("trofeu") ou icone("seta", "link-seta-icone")
"""
from html import escape

_DESENHOS = {
    # taca com duas alcas, haste e base
    "trofeu": '<path d="M7 4h10v5a5 5 0 0 1-10 0z"/>'
              '<path d="M7 6H4v1a4 4 0 0 0 3.4 4M17 6h3v1a4 4 0 0 1-3.4 4"/>'
              '<path d="M12 14v4M8 20h8M9.5 18h5"/>',
    # bandeira no mastro com quadriculado sugerido
    "bandeira": '<path d="M5 21V4"/>'
                '<path d="M5 5c3-1.6 5 1.4 8 .4 2-.7 4-1.2 6-.4v9c-2-.8-4-.3-6 .4-3 1-5-2-8-.4"/>'
                '<path d="M12 5.6v9M5 9.6c3-1.6 5 1.4 8 .4 2-.7 4-1.2 6-.4"/>',
    # capacete de perfil, com viseira
    "capacete": '<path d="M3 15a9 9 0 0 1 18-1v3a2 2 0 0 1-2 2H9c-3.5 0-6-1.5-6-4z"/>'
                '<path d="M21 11.5h-8a2 2 0 0 0-2 2v0a2 2 0 0 0 2 2h8"/>'
                '<path d="M7 19v-2.5"/>',
    # pneu visto de lado, com aro e raios
    "pneu": '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/>'
            '<circle cx="12" cy="12" r="1.25"/>'
            '<path d="M12 7v3.75M16.76 10.45l-3.57 1.16M14.94 16.05l-2.2-3.04M9.06 16.05l2.2-3.04M7.24 10.45l3.57 1.16"/>',
    "calendario": '<rect x="3.5" y="5" width="17" height="15.5" rx="1.5"/>'
                  '<path d="M3.5 10h17M8 3v4M16 3v4M7.5 14h2M11 14h2M14.5 14h2M7.5 17h2M11 17h2"/>',
    # duas pessoas
    "equipe": '<circle cx="9" cy="8" r="3.5"/>'
              '<path d="M2.5 20v-1a5 5 0 0 1 5-5h3a5 5 0 0 1 5 5v1"/>'
              '<path d="M15.5 4.7a3.5 3.5 0 0 1 0 6.6M17.8 14.3a5 5 0 0 1 3.7 4.8v.9"/>',
    "velocimetro": '<path d="M4.2 18.5a9 9 0 1 1 15.6 0z"/>'
                   '<path d="M12 14l4.2-4.2"/><circle cx="12" cy="14" r="1.25"/>'
                   '<path d="M6 14h1.5M7.8 9.8l1.1 1.1M12 8v1.5M16.5 14H18"/>',
    "raio": '<path d="M13.5 2.5 5 13.5h6l-.5 8 8.5-11h-6z"/>',
    # carro de formula visto de cima, frente para cima
    "cupe": '<path d="M2.5 16v-3.5l3-1L9 8h5.5l4 3.5 3 1V16h-2M9.5 16h5M6 11.5h12"/>'
            '<circle cx="7" cy="16.5" r="2.2"/><circle cx="17" cy="16.5" r="2.2"/>',
    "carro": '<path d="M7 3.5h10M12 3.5V7M10.5 7h3l1 5 1 2.5V18h-7v-3.5l1-2.5z"/>'
             '<rect x="3.5" y="5.5" width="3" height="5" rx="1"/>'
             '<rect x="17.5" y="5.5" width="3" height="5" rx="1"/>'
             '<rect x="3.5" y="14" width="3.5" height="6" rx="1"/>'
             '<rect x="17" y="14" width="3.5" height="6" rx="1"/>'
             '<path d="M6.5 8h4M13.5 8h4M7 17h1.5M15.5 17H17M8 20.5h8"/>',
    # tracado fechado com linha de chegada
    "pista": '<path d="M6 18.5a2.8 2.8 0 0 1-2-4.8L11.5 6c2-2 5.7-2.3 7.3-.3 1.6 2.1.2 4.3-2.3 4.6-2.3.3-3 2.4-1.2 3.4 1.5.8 4.7 0 5.2 2.3.3 1.5-.9 2.5-2.5 2.5z"/>'
             '<path d="M8.5 16v5M11.5 16v5"/>',
    "servidor": '<rect x="3.5" y="3.5" width="17" height="7" rx="1.5"/>'
                '<rect x="3.5" y="13.5" width="17" height="7" rx="1.5"/>'
                '<path d="M7 7h.01M7 17h.01M11 7h6M11 17h6"/>',
    "livro": '<path d="M12 6c-2-1.7-5-2-8.5-1.500v14C7 18 10 18.3 12 20c2-1.7 5-2 8.5-1.500v-14C17 4 14 4.3 12 6z"/>'
             '<path d="M12 6v14"/>',
    "seta": '<path d="M4 12h15M13.5 6l6 6-6 6"/>',
    "check": '<path d="M4.5 12.5 9.5 17.5 19.5 7"/>',
    "mensagem": '<path d="M4.5 4.500h15A1.5 1.5 0 0 1 21 6v9.500a1.5 1.5 0 0 1-1.5 1.500H10l-5 4v-4h-.500A1.5 1.5 0 0 1 3 15.500V6a1.5 1.5 0 0 1 1.5-1.500z"/>'
                '<path d="M7.5 9h9M7.5 12.500h6"/>',
    "usuario": '<circle cx="12" cy="8" r="4"/>'
               '<path d="M4.5 20.500V20a6 6 0 0 1 6-6h3a6 6 0 0 1 6 6v.500"/>',
    "monitor": '<rect x="3" y="4" width="18" height="12.5" rx="1.5"/>'
               '<path d="M12 16.500V20M8 20.500h8"/>',
    "download": '<path d="M12 3.500v11.500M7 10.500l5 5 5-5M4 17v2.500a1 1 0 0 0 1 1h14a1 1 0 0 0 1-1V17"/>',
}

NOMES = tuple(_DESENHOS)


def icone(nome, classe=""):
    """Retorna o SVG inline do icone. Nome desconhecido levanta KeyError."""
    desenho = _DESENHOS[nome]
    classes = "icone icone--" + nome
    if classe:
        classes += " " + escape(classe)
    return (f'<svg class="{classes}" viewBox="0 0 24 24" width="24" height="24" fill="none" '
            'stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" '
            f'aria-hidden="true" focusable="false">{desenho}</svg>')
