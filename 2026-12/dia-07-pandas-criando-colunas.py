"""
Dia 07 — pandas: criando colunas calculadas
============================================

Até aqui eu só trabalhei com as colunas que já vinham na tabela:
filtrei, contei, agrupei e tratei os buracos. Mas a pergunta mais
óbvia de uma tabela de vendas ainda não dá para responder direto:

    "Quanto rendeu cada venda?"

Essa resposta não está em nenhuma coluna. Ela nasce de uma conta
entre duas colunas que já existem:

    total da venda = quantidade x preço unitário

Hoje o assunto é esse: criar uma coluna nova a partir das que já
existem. É uma das coisas que mais vou fazer analisando dados,
porque quase nunca a tabela vem com exatamente o número que a
pergunta pede.
"""

import pandas as pd

# A mesma tabelinha de vendas dos dias anteriores (sem buracos hoje,
# para o foco ficar só na coluna nova).
vendas = pd.DataFrame(
    {
        "produto": ["caneta", "caderno", "mochila", "caneta", "lapis", "caderno", "borracha", "mochila"],
        "categoria": ["papelaria", "papelaria", "acessorios", "papelaria", "papelaria", "papelaria", "papelaria", "acessorios"],
        "quantidade": [10, 3, 1, 25, 40, 5, 12, 2],
        "preco_unitario": [2.50, 18.90, 129.90, 2.50, 1.20, 18.90, 3.00, 129.90],
        "canal": ["loja", "online", "loja", "online", "loja", "online", "loja", "online"],
    }
)

# ---------------------------------------------------------------------------
# 1. Criar a coluna nova
#    A receita é:  tabela["nome_novo"] = conta com colunas existentes
#
#    vendas["quantidade"] é a coluna inteira de quantidades, e
#    vendas["preco_unitario"] é a coluna inteira de preços. Quando
#    multiplico uma pela outra, o pandas faz a conta LINHA A LINHA:
#    linha 0 com linha 0, linha 1 com linha 1, e assim por diante.
#    Não preciso escrever um for — a conta entre colunas já percorre
#    a tabela toda de uma vez.
# ---------------------------------------------------------------------------
# O .round(2) no final arredonda para 2 casas decimais, que é como
# dinheiro se escreve — sem ele, contas com decimais às vezes mostram
# coisas como 712.4000000000001 em vez de 712.40.
vendas["total_venda"] = (vendas["quantidade"] * vendas["preco_unitario"]).round(2)

print("== Tabela com a coluna nova: total_venda ==")
print(vendas)

# Conferindo na mão a primeira linha: 10 canetas x R$ 2,50 = R$ 25,00.
# E a terceira: 1 mochila x R$ 129,90 = R$ 129,90. Bateu.

# ---------------------------------------------------------------------------
# 2. Para que serve: agora dá para responder o que antes não dava
#    Com a coluna criada, uso as ferramentas dos dias anteriores
#    em cima dela — soma simples, groupby do Dia 04 e ordenação
#    do Dia 02.
# ---------------------------------------------------------------------------
print("\n== Quanto rendeu tudo junto? ==")
print(vendas["total_venda"].sum().round(2))  # round(2) de novo: é dinheiro

print("\n== Receita por categoria (groupby do Dia 04) ==")
print(vendas.groupby("categoria")["total_venda"].sum())

print("\n== As 3 vendas que mais renderam (sort_values do Dia 02) ==")
print(vendas.sort_values("total_venda", ascending=False).head(3))

# Repare numa coisa interessante: a venda de 25 canetas rendeu
# R$ 62,50, menos que 1 mochila só. Quantidade grande não quer
# dizer receita grande — é o tipo de coisa que só aparece quando
# a coluna calculada existe.

# ---------------------------------------------------------------------------
# 3. Coluna nova a partir de uma coluna só
#    Também dá para transformar uma coluna que já existe. Exemplo:
#    quanto custaria cada item com 10% de desconto? Desconto de 10%
#    significa pagar 90% do preço, ou seja, multiplicar por 0.9.
# ---------------------------------------------------------------------------
vendas["preco_com_desconto"] = vendas["preco_unitario"] * 0.9

print("\n== Preço com 10% de desconto ==")
print(vendas[["produto", "preco_unitario", "preco_com_desconto"]])

# O caderno sai de 18.90 para 17.01 — e alguns valores vêm com
# várias casas decimais em outras contas (o famoso
# 17.010000000000002). Como dinheiro se mostra com 2 casas, aplico
# o mesmo round(2) da coluna total_venda:
vendas["preco_com_desconto"] = vendas["preco_com_desconto"].round(2)

print("\n== O mesmo, arredondado para 2 casas ==")
print(vendas[["produto", "preco_unitario", "preco_com_desconto"]])

# ---------------------------------------------------------------------------
# 4. Cuidado: nome repetido sobrescreve
#    Se eu criar uma coluna com um nome que já existe, o pandas
#    substitui a antiga sem avisar. Foi o que fiz de propósito logo
#    acima (troquei preco_com_desconto pela versão arredondada),
#    mas fazer isso sem querer com uma coluna original — por
#    exemplo, vendas["quantidade"] = ... — apaga o dado de verdade.
#    Regra prática: coluna calculada ganha nome novo; coluna
#    original fica intacta.
# ---------------------------------------------------------------------------

# ---------------------------------------------------------------------------
# Exercício final (~15 min)
# ---------------------------
# 1. Crie uma coluna "comissao" valendo 5% do total_venda de cada
#    linha (dica: multiplicar por 0.05) e arredonde para 2 casas.
# 2. Some a coluna comissao: quanto a loja pagaria de comissão
#    no total?
# 3. Use o groupby para descobrir qual canal (loja ou online)
#    rendeu mais receita no total.
# 4. Filtre só as vendas com total_venda maior que 50 (filtro do
#    Dia 02) e conte quantas são com len().
#
# Escreva o código abaixo e rode o script para conferir.
# ---------------------------------------------------------------------------
