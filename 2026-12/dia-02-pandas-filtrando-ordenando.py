"""
Dia 02 — pandas: filtrando e ordenando dados
================================================

No Dia 01 criamos um DataFrame e resumimos os dados com describe() e
groupby(). Hoje vamos aprender a *escolher* quais linhas e colunas ver —
é o que mais se faz no dia a dia de quem trabalha com dados.

Conceitos de hoje (um de cada vez):
1. loc  -> selecionar por RÓTULO (nome da linha/coluna)
2. iloc -> selecionar por POSIÇÃO (número da linha/coluna, começa em 0)
3. Máscara booleana -> filtrar linhas com uma condição (ex: preco > 10)
4. & e | -> combinar condições ("e" / "ou")
5. isin() -> filtrar por uma LISTA de valores possíveis
6. sort_values() -> ordenar o DataFrame por uma coluna

Pense numa planilha: loc/iloc são como apontar "a linha 3, coluna preço";
a máscara booleana é como aplicar um filtro na planilha.
"""

import pandas as pd

# Mesma base do Dia 01, com duas linhas novas para os exemplos
vendas = pd.DataFrame(
    {
        "produto": ["caneta", "caderno", "mochila", "caneta", "lapis", "caderno", "borracha", "mochila"],
        "categoria": ["papelaria", "papelaria", "acessorios", "papelaria", "papelaria", "papelaria", "papelaria", "acessorios"],
        "quantidade": [10, 3, 1, 25, 40, 5, 12, 2],
        "preco_unitario": [2.50, 18.90, 129.90, 2.50, 1.20, 18.90, 3.00, 129.90],
    }
)
vendas["total"] = vendas["quantidade"] * vendas["preco_unitario"]

print("== Tabela completa ==")
print(vendas)

# ---------------------------------------------------------------------------
# 1. loc: selecionar por rótulo
#    vendas.loc[linhas, colunas] — aqui as linhas são numeradas de 0 a 7
#    e as colunas têm nome, então usamos os nomes.
# ---------------------------------------------------------------------------
print("\n== loc: produto e total das linhas 0 a 2 ==")
print(vendas.loc[0:2, ["produto", "total"]])

# ---------------------------------------------------------------------------
# 2. iloc: selecionar por posição
#    vendas.iloc[linhas, colunas] — usa números, não nomes.
#    iloc[0:3, 0] = linhas 0, 1 e 2, coluna de posição 0 (produto).
#    Atenção: o fim do intervalo NÃO entra (0:3 pega 0, 1 e 2).
# ---------------------------------------------------------------------------
print("\n== iloc: três primeiras linhas, só a coluna produto ==")
print(vendas.iloc[0:3, 0])

# ---------------------------------------------------------------------------
# 3. Máscara booleana: filtrar linhas com uma condição
#    vendas["total"] > 50 devolve True/False para cada linha;
#    passar essa série dentro de vendas[...] fica só com as True.
# ---------------------------------------------------------------------------
print("\n== Vendas com total acima de R$ 50 ==")
caras = vendas[vendas["total"] > 50]
print(caras)

# ---------------------------------------------------------------------------
# 4. Combinar condições com & (e) e | (ou)
#    Cada condição vai entre parênteses — sem eles o Python confunde a ordem.
# ---------------------------------------------------------------------------
print("\n== Papelaria E quantidade maior que 10 ==")
print(vendas[(vendas["categoria"] == "papelaria") & (vendas["quantidade"] > 10)])

print("\n== Produto é caneta OU lápis ==")
print(vendas[(vendas["produto"] == "caneta") | (vendas["produto"] == "lapis")])

# ---------------------------------------------------------------------------
# 5. isin(): quando a lista de valores possíveis é maior
#    Em vez de vários |, passe uma lista: produto está EM ["caneta", "lapis"]?
# ---------------------------------------------------------------------------
print("\n== isin: só caneta e lápis ==")
print(vendas[vendas["produto"].isin(["caneta", "lapis"])])

# ---------------------------------------------------------------------------
# 6. sort_values(): ordenar por uma coluna
#    ascending=False ordena do maior para o menor.
# ---------------------------------------------------------------------------
print("\n== Ordenado por total, do maior para o menor ==")
print(vendas.sort_values("total", ascending=False))

# ---------------------------------------------------------------------------
# Exercício final (~15 min)
# ---------------------------
# 1. Crie um filtro chamado "papelaria_cara": só papelaria COM total acima
#    de R$ 30. Dica: combine duas condições com &.
# 2. Ordene esse resultado por "quantidade", do menor para o maior.
# 3. Responda: qual produto aparece primeiro nessa lista ordenada?
#
# Escreva o código abaixo e rode o script para conferir.
# ---------------------------------------------------------------------------
