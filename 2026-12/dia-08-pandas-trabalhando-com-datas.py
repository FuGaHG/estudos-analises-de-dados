"""
Dia 08 — pandas: trabalhando com datas
========================================

Até agora, minhas tabelas de vendas não tinham uma informação que
quase toda tabela de verdade tem: QUANDO a venda aconteceu.

Sem data, eu consigo responder "quanto vendeu?", mas não consigo
responder perguntas como:

    "Quanto vendeu em cada mês?"
    "Qual foi o dia da semana com mais vendas?"
    "As vendas estão crescendo ou caindo com o tempo?"

Hoje o assunto é esse: transformar texto que parece data em data
de verdade dentro do pandas, e depois extrair pedaços dela
(ano, mês, dia) para conseguir agrupar e comparar.

O problema de partida: quando os dados vêm de um arquivo ou de um
sistema, a data costuma chegar como TEXTO (string), por exemplo
"2026-12-08". Para o Python, isso é só uma sequência de caracteres,
igual a "caneta". Ele não sabe que aquilo é uma data, então não
consegue ordenar direito, nem separar o mês, nem calcular
diferença entre dias.

A solução é converter a coluna com pd.to_datetime(), que ensina
o pandas a enxergar aqueles textos como datas de verdade.
"""

import pandas as pd

# A tabelinha de vendas de sempre, agora com a coluna "data".
# Repare: as datas estão entre aspas, ou seja, são textos.
# O formato "AAAA-MM-DD" (ano-mês-dia) é o mais comum em arquivos
# e bancos de dados — e tem uma vantagem: ordenado como texto,
# ele já fica em ordem cronológica.
vendas = pd.DataFrame(
    {
        "data": [
            "2026-11-28",
            "2026-11-30",
            "2026-12-02",
            "2026-12-05",
            "2026-12-08",
            "2026-12-10",
            "2026-12-12",
            "2026-12-15",
        ],
        "produto": ["caneta", "caderno", "mochila", "caneta", "lapis", "caderno", "borracha", "mochila"],
        "quantidade": [10, 3, 1, 25, 40, 5, 12, 2],
        "preco_unitario": [2.50, 18.90, 129.90, 2.50, 1.20, 18.90, 3.00, 129.90],
    }
)

# A coluna calculada do Dia 07 continua valendo aqui:
vendas["total_venda"] = (vendas["quantidade"] * vendas["preco_unitario"]).round(2)

print("== Tabela original (data ainda é texto) ==")
print(vendas)
print()
print("Tipo da coluna data:", vendas["data"].dtype)
# dtype é o "tipo" da coluna. Para texto, o pandas mostra "object".
# Se a coluna fosse data de verdade, mostraria "datetime64[ns]".

# ---------------------------------------------------------------------------
# 1. Converter texto em data com pd.to_datetime()
#    A receita é:  tabela["coluna"] = pd.to_datetime(tabela["coluna"])
#
#    pd.to_datetime() lê cada texto da coluna, entende que ele
#    representa uma data e devolve a coluna convertida. Como no
#    Dia 07, atribuir de volta para o mesmo nome substitui a
#    coluna antiga — aqui é de propósito, porque quero a versão
#    convertida no lugar da versão em texto.
# ---------------------------------------------------------------------------
vendas["data"] = pd.to_datetime(vendas["data"])

print("\n== Depois da conversão ==")
print(vendas)
print()
print("Tipo da coluna data agora:", vendas["data"].dtype)
# Agora o dtype é datetime64[ns]: data de verdade.

# Visualmente a tabela quase não muda. A diferença é o que dá
# para FAZER com a coluna a partir de agora.

# ---------------------------------------------------------------------------
# 2. Extrair pedaços da data com .dt
#    Quando a coluna é data de verdade, ela ganha um acessório
#    chamado .dt, que deixa pegar cada pedaço separado:
#
#        vendas["data"].dt.year    -> o ano   (2026)
#        vendas["data"].dt.month   -> o mês   (11 ou 12)
#        vendas["data"].dt.day     -> o dia   (28, 30, 2, ...)
#
#    Cada um desses devolve uma coluna nova de números, que posso
#    guardar na tabela com a receita do Dia 07.
# ---------------------------------------------------------------------------
vendas["ano"] = vendas["data"].dt.year
vendas["mes"] = vendas["data"].dt.month
vendas["dia"] = vendas["data"].dt.day

print("\n== Tabela com ano, mês e dia separados ==")
print(vendas[["data", "ano", "mes", "dia", "produto", "total_venda"]])

# ---------------------------------------------------------------------------
# 3. Para que serve: receita por mês
#    Com a coluna "mes" criada, uso o groupby do Dia 04 para somar
#    o total_venda de cada mês. É exatamente a pergunta
#    "quanto vendeu em cada mês?" do começo do arquivo.
# ---------------------------------------------------------------------------
print("\n== Receita por mês ==")
print(vendas.groupby("mes")["total_venda"].sum())

# Novembro teve só 2 vendas nesta tabelinha (dias 28 e 30), então
# comparar os meses direto engana um pouco — dezembro teve mais
# dias de venda registrados. Guardar essa desconfiança faz parte
# do trabalho: o número sozinho não conta a história inteira.

# ---------------------------------------------------------------------------
# 4. Ordenar e filtrar por data
#    Data de verdade também pode ser comparada. Filtrar vendas a
#    partir de um dia é igual ao filtro do Dia 02, só que
#    comparando com uma data escrita como texto "AAAA-MM-DD" —
#    o pandas entende a comparação porque a coluna é datetime.
# ---------------------------------------------------------------------------
print("\n== Vendas a partir de 2026-12-08 ==")
print(vendas[vendas["data"] >= "2026-12-08"][["data", "produto", "total_venda"]])

# E ordenar pela data é o sort_values do Dia 02, sem novidade:
print("\n== Da venda mais recente para a mais antiga ==")
print(vendas.sort_values("data", ascending=False)[["data", "produto", "total_venda"]].head(3))

# ---------------------------------------------------------------------------
# Exercício final (~15 min)
# ---------------------------
# 1. Crie uma coluna "dia_da_semana" usando .dt.dayofweek.
#    Atenção: ele devolve um número, não o nome do dia —
#    0 é segunda-feira, 1 é terça, ..., 6 é domingo.
#    Imprima data e dia_da_semana lado a lado e confira um dia
#    na mão (por exemplo: 2026-12-15 foi uma terça-feira, então
#    o número dela tem que ser 1).
# 2. Use o groupby para somar o total_venda por dia_da_semana.
#    Qual número de dia rendeu mais nesta tabelinha?
# 3. Filtre só as vendas de dezembro (mes == 12) e some o
#    total_venda delas. Confira se bate com a receita de
#    dezembro que o groupby do passo 3 mostrou.
# 4. Desafio: filtre as vendas entre 2026-12-05 e 2026-12-12
#    (dica: dois filtros ligados com &, como no Dia 02, cada um
#    entre parênteses) e conte quantas são com len().
#
# Escreva o código abaixo e rode o script para conferir.
# ---------------------------------------------------------------------------
