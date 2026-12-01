"""Graficos das temporadas 1, 2 e 3 em HTML + CSS puro (sem JavaScript).

Cada funcao devolve um <figure class="grafico grafico--NOME">. O visual esta em
brl/css/charts.css. Os numeros vem de data.py ou sao calculados dele.
Totais de equipe sao os oficiais: nunca derivados da soma dos pilotos.
Entre temporadas so se compara contagem e posicao, nunca pontos.
Nenhum elemento tem id: o mesmo grafico pode aparecer duas vezes na pagina.
"""

from html import escape

import data
from icons import icone
from logos import marca as logo



def _temporada(temporada):
    """(pilotos, totais oficiais de equipe, informacoes das equipes)."""
    if temporada == 2:
        return data.S2_PILOTOS, data.S2_EQUIPES, data.S2_EQUIPES_INFO
    if temporada == 3:
        return data.S3_PILOTOS, data.S3_EQUIPES, data.EQUIPES
    raise ValueError(f"temporada sem dados: {temporada}")


def _figura(nome, titulo, descricao, corpo):
    return (
        f'<figure class="grafico grafico--{nome}">\n'
        "<figcaption>\n"
        f"<strong>{escape(titulo)}</strong>\n"
        f'<span class="g-descricao">{escape(descricao)}</span>\n'
        "</figcaption>\n"
        f"{corpo}\n"
        "</figure>"
    )


def _barra(valor, maximo, classe=""):
    """Barra decorativa: o valor sempre aparece tambem em texto."""
    largura = 100 * valor / maximo if maximo else 0
    classes = f"g-barra {classe}".strip()
    return (
        f'<span class="{classes}" aria-hidden="true">'
        f'<span class="g-preenchimento" style="width:{largura:.2f}%;--v:{largura:.2f}%"></span></span>'
    )


def _pontos(valor):
    unidade = "ponto" if valor == 1 else "pontos"
    return f'<span class="g-valor">{valor}<span class="g-oculto"> {unidade}</span></span>'


def _montadora(marca):
    return f'<span class="g-montadora">{logo(marca.lower(), marca)}</span>'


def _selo(texto):
    return f' <span class="g-selo">{icone("trofeu", "g-icone")}{escape(texto)}</span>'


def _classes_item(posicao):
    """Destaque de podio e de campeao. A posicao tambem esta sempre escrita."""
    classes = "g-item"
    if posicao <= 3:
        classes += f" g-item--podio g-item--p{posicao}"
    if posicao == 1:
        classes += " g-item--lider"
    return classes


def _ranking(itens):
    return '<ol class="g-lista">\n' + "\n".join(itens) + "\n</ol>"


def _linha(posicao, nome, detalhe, valor, maximo, selo=""):
    """Item de ranking. O primeiro leva o selo escrito de campeao."""
    marca = _selo(selo) if selo else ""
    extra = f' <span class="g-detalhe">{detalhe}</span>' if detalhe else ""
    return (
        f'<li class="{_classes_item(posicao)}">'
        f'<span class="g-posicao">{posicao}</span> '
        f'<span class="g-nome"><span class="g-titular">{escape(nome)}</span>{marca} '
        f"{extra}</span> "
        f"{_pontos(valor)}"
        f"{_barra(valor, maximo)}"
        "</li>"
    )


def _tabela_s1():
    """Temporada 1: so a ordem final. Sem barras, porque o bonus dos playoffs
    faz os totais dos dois grupos nao serem comparaveis."""
    equipe_de = {
        piloto: data.S1_EQUIPES_NOME[chave]
        for chave, lista in data.S1_LINEUP.items()
        for _, piloto in lista
    }
    playoffs = {nome for nome, _ in data.S1_ROUND_OF_8}
    grupos = [("Pilotos dos playoffs", []), ("Demais pilotos", [])]
    for posicao, (nome, pontos) in enumerate(data.S1_PILOTOS, 1):
        campeao = nome == data.S1_CAMPEAO
        if pontos is None:
            valor = '<span class="g-sem-total">venceu a final</span>'
        else:
            valor = str(pontos)
        classe = ' class="g-linha-campeao"' if campeao else ""
        grupos[0 if nome in playoffs else 1][1].append(
            f"<tr{classe}><td>{posicao}º</td>"
            f'<th scope="row"><span class="g-titular">{escape(nome)}</span>'
            f'{_selo("Campeão") if campeao else ""} '
            + (f'<span class="g-detalhe">{escape(equipe_de[nome])}</span>' if nome in equipe_de else "")
            + f"</th><td>{valor}</td></tr>"
        )
    corpos = "\n".join(
        f'<tbody>\n<tr class="g-grupo-linha"><th colspan="3" scope="colgroup">{titulo}'
        "</th></tr>\n" + "\n".join(linhas) + "\n</tbody>"
        for titulo, linhas in grupos
    )
    return _figura(
        "pilotos",
        "Classificação de pilotos",
        f"A ordem final dos {len(data.S1_PILOTOS)} pilotos. Quem foi aos playoffs ganhou um "
        "bônus de pontos, por isso os totais dos dois grupos não se comparam.",
        '<table class="g-posicoes">\n'
        '<caption class="g-oculto">Posições finais dos pilotos na temporada 1</caption>\n'
        '<thead><tr><th scope="col"><abbr title="Posição">Pos.</abbr></th>'
        '<th scope="col">Piloto</th><th scope="col">Pontos</th></tr></thead>\n'
        f"{corpos}\n</table>",
    )


def grafico_pilotos(temporada=3):
    if temporada == 1:
        return _tabela_s1()
    classificacao, _, equipes = _temporada(temporada)
    maximo = max(p for _, _, p in classificacao)
    itens = [
        _linha(i, nome, escape(equipes[equipe][1]), pontos, maximo,
               "Campeão" if i == 1 else "")
        for i, (nome, equipe, pontos) in enumerate(classificacao, 1)
    ]
    return _figura(
        "pilotos",
        "Classificação de pilotos",
        f"Os pontos finais dos {len(classificacao)} pilotos.",
        _ranking(itens),
    )


def grafico_disputa_titulo(n=6, temporada=3):
    classificacao, _, equipes = _temporada(temporada)
    pilotos = classificacao[:max(1, n)]
    lider = pilotos[0][2]
    itens = []
    for i, (nome, equipe, pontos) in enumerate(pilotos, 1):
        diferenca = lider - pontos
        if i == 1:
            selo = _selo("Campeão")
            destaque = '<span class="g-diferenca g-diferenca--lider">Líder</span>'
        else:
            selo = ""
            destaque = (
                '<span class="g-diferenca">'
                f'<span aria-hidden="true">&minus;{diferenca}</span>'
                f'<span class="g-oculto">, {diferenca} pontos atrás do líder</span>'
                "</span>"
            )
        itens.append(
            f'<li class="{_classes_item(i)}">'
            f'<span class="g-posicao">{i}</span> '
            f'<span class="g-nome"><span class="g-titular">{escape(nome)}</span>{selo} '
            f'<span class="g-detalhe">{escape(equipes[equipe][1])}, '
            f"{pontos} pontos</span></span> "
            f"{destaque}"
            f'{_barra(pontos, lider, "g-barra--falta")}'
            "</li>"
        )
    if len(pilotos) > 1:
        descricao = (
            f"Os {len(pilotos)} primeiros e a distância de cada um até o líder. "
            "Parte colorida: pontos do piloto. Parte clara: diferença para o líder."
        )
    else:
        descricao = "Pontos do líder."
    return _figura("titulo", "Disputa do título", descricao, _ranking(itens))


def grafico_equipes(temporada=3):
    if temporada == 1:
        # nao foi informado qual montadora cada equipe usava: so nome e total
        linhas = [(data.S1_EQUIPES_NOME[chave], "", pontos)
                  for chave, pontos in data.S1_EQUIPES]
        complemento = ""
    else:
        _, totais, equipes = _temporada(temporada)
        linhas = []
        for chave, pontos in totais:
            nome, _, extra = equipes[chave]
            if temporada == 2:
                # o modelo e so informativo: sem cor e sem ranking por modelo
                detalhe = f'<span class="g-modelo">{escape(data.S2_MODELOS[extra])}</span>'
            else:
                detalhe = _montadora(extra)
            linhas.append((nome, detalhe, pontos))
        complemento = (", com o modelo de Viper de cada uma" if temporada == 2
                       else ", com a montadora de cada uma")
    maximo = max(p for _, _, p in linhas)
    itens = [
        _linha(i, nome, detalhe, pontos, maximo, "Campeã" if i == 1 else "")
        for i, (nome, detalhe, pontos) in enumerate(linhas, 1)
    ]
    return _figura(
        "equipes",
        "Classificação de equipes",
        f"Totais oficiais das {len(linhas)} equipes{complemento}.",
        _ranking(itens),
    )


def grafico_montadoras(temporada=3):
    if temporada == 1:
        marcas = [(marca, pontos, None) for marca, pontos in data.S1_MONTADORAS]
        descricao = "Os pontos de cada montadora na temporada."
    elif temporada == 3:
        marcas = data.S3_MONTADORAS
        descricao = "A soma dos pontos das equipes de cada montadora."
    else:
        raise ValueError(f"temporada sem montadoras: {temporada}")
    maximo = max(p for _, p, _ in marcas)
    itens = []
    for i, (marca, pontos, equipes) in enumerate(marcas):
        selo = _selo("Campeã") if i == 0 else ""
        lista = (f'<span class="g-detalhe">Equipes: {escape(", ".join(equipes))}</span>'
                 if equipes else "")
        itens.append(
            f'<li class="g-item g-item--{marca.lower()}">'
            f'<span class="g-nome"><span class="g-titular">{logo(marca.lower(), marca)}</span>{selo}</span> '
            f"{_pontos(pontos)}"
            f"{_barra(pontos, maximo)}"
            f"{lista}"
            "</li>"
        )
    return _figura("montadoras", "Campeonato de montadoras", descricao, _ranking(itens))


def grafico_duelos(temporada=3):
    classificacao, totais, equipes = _temporada(temporada)
    # escala unica para todas as equipes: barras comparaveis entre os blocos
    maximo = max(p for _, _, p in classificacao)
    blocos = []
    for chave, _ in totais:
        dupla = [(nome, p) for nome, equipe, p in classificacao if equipe == chave]
        if len(dupla) < 2:
            continue
        dupla.sort(key=lambda x: -x[1])
        vantagem = dupla[0][1] - dupla[1][1]
        if vantagem:
            unidade = "ponto" if vantagem == 1 else "pontos"
            resumo = f"{dupla[0][0]}: {vantagem} {unidade} sobre {dupla[1][0]}."
        else:
            resumo = f"{dupla[0][0]} e {dupla[1][0]} empatados em pontos."
        linhas = []
        for i, (nome, pontos) in enumerate(dupla):
            classe = "g-item g-item--frente" if i == 0 and vantagem else "g-item"
            linhas.append(
                f'<li class="{classe}">'
                f'<span class="g-nome"><span class="g-titular">{escape(nome)}</span></span> '
                f"{_pontos(pontos)}"
                f"{_barra(pontos, maximo)}"
                "</li>"
            )
        blocos.append(
            '<li class="g-grupo">'
            f'<p class="g-grupo-nome">{escape(equipes[chave][0])}</p>'
            f'<p class="g-resumo">{escape(resumo)}</p>\n'
            f"{_ranking(linhas)}"
            "</li>"
        )
    return _figura(
        "duelos",
        "Duelos internos",
        "A escala das barras é a mesma em todos "
        "os blocos.",
        '<ul class="g-grupos">\n' + "\n".join(blocos) + "\n</ul>",
    )


def grafico_comparativo_temporadas():
    """Somente contagens. Pontos nunca sao comparados entre temporadas."""
    corridas_s1 = sum(len(fase) for fase in data.S1_CALENDARIO.values())
    metricas = [
        ("Corridas no calendário",
         (corridas_s1, len(data.S2_CALENDARIO), len(data.S3_CALENDARIO))),
        ("Pilotos na classificação",
         (len(data.S1_PILOTOS), len(data.S2_PILOTOS), len(data.S3_PILOTOS))),
        ("Equipes na classificação",
         (len(data.S1_EQUIPES), len(data.S2_EQUIPES), len(data.S3_EQUIPES))),
    ]
    blocos = []
    for rotulo, valores in metricas:
        maximo = max(valores)
        linhas = "\n".join(
            f'<li class="g-item g-item--s{numero}">'
            f'<span class="g-nome">Temporada {numero}</span> '
            f'<span class="g-valor">{valor}</span>'
            f"{_barra(valor, maximo)}"
            "</li>"
            for numero, valor in enumerate(valores, 1)
        )
        blocos.append(
            '<li class="g-metrica">'
            f'<p class="g-metrica-nome">{rotulo}</p>\n'
            f'<ul class="g-lista">\n{linhas}\n</ul>'
            "</li>"
        )
    return _figura(
        "comparativo",
        "Três temporadas em números",
        "O tamanho de cada temporada disputada.",
        '<ul class="g-metricas">\n' + "\n".join(blocos) + "\n</ul>",
    )


def _vaga(classe, nome, notas):
    linhas = "".join(f' <span class="g-como">{nota}</span>' for nota in notas)
    return (f'<li class="g-vaga {classe}">'
            f'<span class="g-vaga-nome">{escape(nome)}</span>{linhas}</li>')


def _fase(chave, nome, resumo, vagas):
    return (
        f'<li class="g-fase g-fase--{chave}">'
        f'<p class="g-fase-nome"><b>{nome}</b> <span>{resumo}</span></p>\n'
        '<ol class="g-vagas">\n' + "\n".join(vagas) + "\n</ol></li>"
    )


def grafico_playoffs():
    """Chaveamento da temporada 1: Round of 8, Champ 4 e campeao.

    Nao e mata-mata em pares: cada linha e o caminho de um piloto. As listas
    com o estado escrito em cada vaga sao o proprio equivalente em texto.
    Nenhum total de pontos aparece aqui.
    """
    posicao = {nome: i for i, (nome, _) in enumerate(data.S1_PILOTOS, 1)}
    oito = dict(data.S1_ROUND_OF_8)
    quatro = dict(data.S1_CHAMP4)
    campeao = data.S1_CAMPEAO
    finalistas = sorted(quatro, key=posicao.get)
    fora = sorted((nome for nome in oito if nome not in quatro), key=posicao.get)
    local_final = data.S1_CALENDARIO["champ4"][0][1]

    def caminho(nome):
        return " g-vaga--caminho" if nome == campeao else ""

    def entrou(como):
        return "vitória" if como == "vitoria" else "pontos"

    vagas_oito = [
        _vaga("g-vaga--segue" + caminho(nome), nome,
              [f"entrou por {entrou(oito[nome])}", "avançou"])
        for nome in finalistas
    ] + [
        _vaga("g-vaga--fora", nome, [f"entrou por {entrou(oito[nome])}", "parou aqui"])
        for nome in fora
    ]
    vagas_quatro = [
        _vaga("g-vaga--segue" + caminho(nome), nome,
              [f"avançou por {entrou(quatro[nome])}",
               "levou o título" if nome == campeao else f"terminou em {posicao[nome]}º"])
        for nome in finalistas
    ]
    vaga_final = [
        _vaga("g-vaga--campeao g-vaga--caminho", campeao,
              [f"venceu a final em {escape(local_final)}"])
    ]
    corpo = (
        '<ol class="g-chave">\n'
        + _fase("oito", "Round of 8", f"{len(oito)} pilotos", vagas_oito) + "\n"
        + _fase("quatro", "Champ 4", f"{len(quatro)} pilotos", vagas_quatro) + "\n"
        + _fase("final", f"Campeão{icone('trofeu', 'g-icone')}", "temporada 1", vaga_final)
        + "\n</ol>"
    )
    return _figura(
        "playoffs",
        "Playoffs da temporada 1",
        "Formato reduzido inspirado na NASCAR. A linha dourada mostra o caminho "
        f"de {campeao} até o título.",
        corpo,
    )


def _mudanca(antes, depois):
    """(sentido, texto longo, texto curto). Numero de posicao menor e melhor."""
    casas = antes - depois
    unidade = "posição" if abs(casas) == 1 else "posições"
    if casas > 0:
        return "subiu", f"subiu {casas} {unidade}", f"subiu {casas}"
    if casas < 0:
        return "caiu", f"caiu {-casas} {unidade}", f"caiu {-casas}"
    return "igual", "mesma posição", "manteve"


def _seta(sentido):
    if sentido == "igual":
        return ""
    return icone("seta", f"g-icone g-icone--{sentido}")


def grafico_evolucao_pilotos():
    """Grafico de inclinacao (posicao S2 -> S3) e a mesma informacao em tabela.

    O desenho e escondido de leitores de tela; a tabela e o equivalente em
    texto. Cada posicao e uma linha da grade, em escala real.
    """
    # ordem da classificacao da temporada 3
    pilotos = sorted(data.PILOTOS_S2_S3, key=lambda x: x[2])
    posicoes = [x for _, antes, depois in pilotos for x in (antes, depois)]
    base = min(posicoes) - 1  # a escala comeca na melhor posicao presente
    linhas = max(posicoes) - base

    trilhas, marcos_s2, marcos_s3, tabela = [], [], [], []
    for i, (nome, antes, depois) in enumerate(pilotos, 1):
        sentido, texto, curto = _mudanca(antes, depois)
        y1, y2 = (antes - base) * 10 - 5, (depois - base) * 10 - 5
        classes = f"g-t{i} g-{sentido}"
        trilhas.append(
            f'<path class="g-trilha {classes}" d="M0 {y1} C45 {y1} 55 {y2} 100 {y2}" '
            'vector-effect="non-scaling-stroke"/>'
        )
        marcos_s2.append(
            f'<span class="g-marco {classes}" style="grid-row:{antes - base}">{antes}º</span>'
        )
        marcos_s3.append(
            f'<span class="g-marco {classes}" style="grid-row:{depois - base}">'
            f"<b>{depois}º</b>"
            f'<span class="g-ficha"><span class="g-quem">{escape(nome)}</span>'
            f'<span class="g-sentido">{_seta(sentido)}{curto}</span></span>'
            "</span>"
        )
        tabela.append(
            f'<tr class="g-t{i}"><th scope="row">{escape(nome)}</th>'
            f"<td>{antes}º</td><td>{depois}º</td>"
            f'<td class="g-{sentido}">{_seta(sentido)}{texto}</td></tr>'
        )

    corpo = (
        f'<div class="g-inclinacao" style="--g-linhas:{linhas}" aria-hidden="true">\n'
        '<span class="g-eixo g-eixo--s2">T2</span>'
        '<span class="g-eixo g-eixo--s3">T3</span>\n'
        '<div class="g-coluna g-coluna--s2">' + "".join(marcos_s2) + "</div>\n"
        f'<svg class="g-trilhas" viewBox="0 0 100 {linhas * 10}" '
        'preserveAspectRatio="none" focusable="false">' + "".join(trilhas) + "</svg>\n"
        '<div class="g-coluna g-coluna--s3">' + "".join(marcos_s3) + "</div>\n"
        "</div>\n"
        '<table class="g-tabela">\n'
        '<caption class="g-oculto">Posição de cada piloto nas temporadas 2 e 3</caption>\n'
        '<thead><tr><th scope="col">Piloto</th>'
        '<th scope="col"><abbr title="Temporada 2">T2</abbr></th>'
        '<th scope="col"><abbr title="Temporada 3">T3</abbr></th>'
        '<th scope="col">Mudança</th></tr></thead>\n'
        "<tbody>\n" + "\n".join(tabela) + "\n</tbody>\n</table>"
    )
    return _figura(
        "evolucao",
        "Posições: temporadas 2 e 3",
        "Linha cheia: subiu. Linha tracejada: caiu.",
        corpo,
    )
