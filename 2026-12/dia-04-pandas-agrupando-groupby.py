"""
Dia 04 — pandas: agrupando com groupby (somar e tirar média por grupo)
=======================================================================

No Dia 03 a gente contou quantas vezes cada valor aparece.
Hoje a pergunta muda um pouco: em vez de só contar linhas, queremos
resumir um número dentro de cada grupo. Por exemplo:

- Quanto faturou cada categoria no total?
- Qual foi o ticket médio (valor médio por venda) de cada canal?

Para isso existe o groupby(). O nome vem do inglês "group by"
(agrupar por). A ideia tem três passos, sempre nesta ordem:

1. AGRUPAR   -> separar as linhas em grupos (ex.: papelaria / acessórios)
2. CALCULAR  -> aplicar uma conta em cada grupo (somar, tirar média...)
3. JUNTAR    -> o pandas devolve uma tabelinha com uma linha por grupo

Pense numa planilha: é o mesmo raciocínio de uma tabela dinâmica
(pivot table) do Excel — escolher a coluna do grupo e a conta a fazer.

A sintaxe segue sempre este molde:

    df.groupby("coluna_do_grupo")["coluna_do_numero"].sum()

Lendo da esquerda para a direita: "no DataFrame, agrupe pela coluna X,
pegue a coluna Y e some". Trocar .sum() por .mean() muda a conta
para média, e .count() conta quantas linhas há em cada grupo.
"""

import pandas as pd

# Mesma base dos dias anteriores, para comparar os resultados
vendas = pd.DataFrame(
    {
        "produto": ["caneta", "caderno", "mochila", "caneta", "lapis", "caderno", "borracha", "mochila"],
        "categoria": ["papelaria", "papelaria", "acessorios", "papelaria", "papelaria", "papelaria", "papelaria", "acessorios"],
        "quantidade": [10, 3, 1, 25, 40, 5, 12, 2],
        "preco_unitario": [2.50, 18.90, 129.90, 2.50, 1.20, 18.90, 3.00, 129.90],
        "canal": ["loja", "online", "loja", "online", "loja", "online", "loja", "online"],
    }
)
vendas["total"] = vendas["quantidade"] * vendas["preco_unitario"]

print("== Tabela completa ==")
print(vendas)

# ---------------------------------------------------------------------------
# 1. groupby + sum(): quanto faturou cada categoria?
#    "sum" é somar. As linhas de papelaria viram um grupo, as de
#    acessórios viram outro, e a coluna "total" é somada dentro de cada um.
# ---------------------------------------------------------------------------
print("\n== Faturamento total por categoria ==")
print(vendas.groupby("categoria")["total"].sum())

# ---------------------------------------------------------------------------
# 2. groupby + mean(): qual o valor médio de uma venda em cada canal?
#    "mean" é média. Repare que a média aqui é por linha (por venda),
#    não por item vendido.
# ---------------------------------------------------------------------------
print("\n== Valor médio por venda, por canal ==")
print(vendas.groupby("canal")["total"].mean().round(2))

# ---------------------------------------------------------------------------
# 3. groupby + count(): quantas vendas em cada categoria?
#    É parecido com o value_counts() do Dia 03 — a diferença é que o
#    groupby deixa a gente trocar a conta (sum, mean, count...) mantendo
#    o mesmo molde.
# ---------------------------------------------------------------------------
print("\n== Quantidade de vendas por categoria ==")
print(vendas.groupby("categoria")["total"].count())

# ---------------------------------------------------------------------------
# 4. Mais de uma conta de uma vez com agg()
#    "agg" vem de "aggregate" (agregar/resumir). Passamos uma lista com
#    os nomes das contas e o resultado vem como DataFrame, uma coluna
#    para cada conta. Útil para montar um resuminho por grupo.
# ---------------------------------------------------------------------------
print("\n== Resumo por categoria: vendas, faturamento e ticket médio ==")
resumo = vendas.groupby("categoria")["total"].agg(["count", "sum", "mean"]).round(2)
print(resumo)

# ---------------------------------------------------------------------------
# 5. Agrupando por produto: quantos itens de cada produto foram vendidos?
#    Aqui somamos a coluna "quantidade", não o dinheiro. O molde é o
#    mesmo — só muda a coluna do número.
# ---------------------------------------------------------------------------
print("\n== Itens vendidos por produto ==")
print(vendas.groupby("produto")["quantidade"].sum())

# ---------------------------------------------------------------------------
# Exercício final (~15 min)
# ---------------------------
# 1. Quanto faturou cada canal (loja x online)? Use groupby + sum()
#    na coluna "total", agrupando por "canal".
# 2. Qual produto gerou mais faturamento? Agrupe por "produto",
#    some "total" e compare os valores. (Dica: dá para encadear
#    .sort_values(ascending=False) do Dia 02 no resultado.)
# 3. Monte um resumo por canal com agg(["count", "sum", "mean"]) e
#    responda: o canal que vende mais vezes é também o que fatura mais?
#
# Escreva o código abaixo e rode o script para conferir.
# ---------------------------------------------------------------------------
