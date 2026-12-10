"""
Dia 03 — pandas: contando valores com value_counts, unique e nunique
=====================================================================

No Dia 01 a gente citou o value_counts() de passagem, sem explicar.
Hoje vamos entender de verdade como contar o que aparece nos dados —
uma das perguntas mais comuns de quem trabalha com dados:
"quantas vezes cada coisa aparece?"

Conceitos de hoje (um de cada vez):
1. value_counts() -> conta quantas vezes cada valor aparece numa coluna
2. normalize=True -> a mesma contagem, mas em proporção (0 a 1)
3. unique()       -> lista os valores diferentes, sem repetir nenhum
4. nunique()      -> quantos valores diferentes existem (só o número)

Pense numa planilha: value_counts() é como usar "contar valores" numa
coluna e ver o ranking do mais frequente para o menos frequente.
"""

import pandas as pd

# Mesma base dos dias anteriores, agora com a coluna "canal"
# (onde a venda aconteceu: na loja física ou online)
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
# 1. value_counts(): quantas vezes cada valor aparece?
#    O resultado é uma Series ordenada do mais frequente para o menos.
# ---------------------------------------------------------------------------
print("\n== value_counts: quantas vendas de cada produto? ==")
print(vendas["produto"].value_counts())

print("\n== value_counts: quantas vendas por categoria? ==")
print(vendas["categoria"].value_counts())

# ---------------------------------------------------------------------------
# 2. normalize=True: a contagem em proporção (fração de 1)
#    Multiplicar por 100 vira porcentagem — útil para falar
#    "x% das vendas foram de papelaria".
# ---------------------------------------------------------------------------
print("\n== Proporção de vendas por canal (normalize=True) ==")
print(vendas["canal"].value_counts(normalize=True))

print("\n== Mesma coisa, em porcentagem ==")
print((vendas["canal"].value_counts(normalize=True) * 100).round(1))

# ---------------------------------------------------------------------------
# 3. unique(): quais são os valores diferentes?
#    Devolve um array com cada valor uma única vez, na ordem em que aparece.
# ---------------------------------------------------------------------------
print("\n== unique: quais produtos existem na tabela? ==")
print(vendas["produto"].unique())

# ---------------------------------------------------------------------------
# 4. nunique(): quantos valores diferentes existem? (só o número)
#    "nunique" = "number of unique" (número de únicos).
# ---------------------------------------------------------------------------
print("\n== nunique: quantos produtos diferentes? ==")
print(vendas["produto"].nunique())

print("\n== nunique: quantas categorias diferentes? ==")
print(vendas["categoria"].nunique())

# ---------------------------------------------------------------------------
# 5. Juntando com o Dia 02: contar só dentro de um filtro
#    Primeiro filtramos (máscara booleana), depois contamos.
# ---------------------------------------------------------------------------
print("\n== Só papelaria: quantas vendas de cada produto? ==")
papelaria = vendas[vendas["categoria"] == "papelaria"]
print(papelaria["produto"].value_counts())

# ---------------------------------------------------------------------------
# Exercício final (~15 min)
# ---------------------------
# 1. Use value_counts() na coluna "canal" e responda: qual canal teve
#    mais vendas, loja ou online?
# 2. Com normalize=True, qual é a porcentagem de vendas online?
#    (Dica: multiplique o resultado por 100.)
# 3. Quantos preços unitários diferentes existem na tabela?
#    (Dica: nunique() na coluna "preco_unitario".)
# 4. Bônus: filtre só as vendas do canal "online" e conte os produtos
#    com value_counts(). O produto mais vendido online é o mesmo
#    que o mais vendido no geral?
#
# Escreva o código abaixo e rode o script para conferir.
# ---------------------------------------------------------------------------
