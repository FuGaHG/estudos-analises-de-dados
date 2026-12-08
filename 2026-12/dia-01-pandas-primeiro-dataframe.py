"""
Dia 01 — pandas: primeiro DataFrame e estatísticas descritivas

Conceitos: criar um DataFrame, selecionar colunas, filtrar linhas
e resumir os dados com describe(), mean(), median() e value_counts().
"""

import pandas as pd

vendas = pd.DataFrame(
    {
        "produto": ["caneta", "caderno", "mochila", "caneta", "lapis", "caderno"],
        "categoria": ["papelaria", "papelaria", "acessorios", "papelaria", "papelaria", "papelaria"],
        "quantidade": [10, 3, 1, 25, 40, 5],
        "preco_unitario": [2.50, 18.90, 129.90, 2.50, 1.20, 18.90],
    }
)

# Nova coluna calculada
vendas["total"] = vendas["quantidade"] * vendas["preco_unitario"]

print("== Primeiras linhas ==")
print(vendas.head())

print("\n== Estatísticas descritivas ==")
print(vendas[["quantidade", "preco_unitario", "total"]].describe())

print("\n== Receita total por produto ==")
print(vendas.groupby("produto")["total"].sum().sort_values(ascending=False))

print("\n== Ticket médio ==")
print(f"R$ {vendas['total'].mean():.2f}")

# Exercício: filtre apenas as vendas acima de R$ 50 e some a receita delas
acima_de_50 = vendas[vendas["total"] > 50]
print("\n== Vendas acima de R$ 50 ==")
print(acima_de_50)
print(f"Receita dessas vendas: R$ {acima_de_50['total'].sum():.2f}")
