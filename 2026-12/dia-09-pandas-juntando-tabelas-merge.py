"""
Dia 09 — pandas: juntando duas tabelas com merge
=================================================

Até aqui, cada exercício usou uma tabela só. Na vida real, os dados
quase nunca vêm todos numa tabela única: eles vêm separados.

Exemplo simples, com a papelaria dos dias anteriores:

- A tabela de VENDAS sabe o que foi vendido e quanto: produto e
  quantidade. Mas ela não sabe a categoria nem o preço de cada
  produto.
- A tabela de PRODUTOS é o cadastro: cada produto com sua categoria
  e seu preço. Mas ela não sabe o que foi vendido.

Nenhuma das duas, sozinha, responde "quanto rendeu cada categoria?".
Para responder, preciso JUNTAR as duas: para cada venda, buscar no
cadastro a categoria e o preço daquele produto.

É para isso que serve o merge (em inglês, "mesclar"). Ele é o
equivalente, no pandas, do JOIN que vou estudar depois em SQL —
a ideia é a mesma, só muda a sintaxe.

A peça central do merge é a CHAVE: a coluna que as duas tabelas têm
em comum e que serve para casar as linhas. Aqui, a chave é a coluna
"produto": o nome "caneta" na tabela de vendas casa com o nome
"caneta" no cadastro.
"""

import pandas as pd

# Tabela 1: as vendas do dia. Repare que ela NÃO tem preço nem
# categoria — só o produto e a quantidade vendida.
vendas = pd.DataFrame(
    {
        "produto": ["caneta", "caderno", "mochila", "caneta", "lapis", "borracha"],
        "quantidade": [10, 3, 1, 25, 40, 12],
    }
)

# Tabela 2: o cadastro de produtos. Cada produto aparece uma vez,
# com a categoria e o preço dele.
produtos = pd.DataFrame(
    {
        "produto": ["caneta", "caderno", "mochila", "lapis", "borracha"],
        "categoria": ["escrita", "papelaria", "acessorios", "escrita", "papelaria"],
        "preco_unitario": [2.50, 18.90, 129.90, 1.20, 3.00],
    }
)

print("== Vendas (sem preço, sem categoria) ==")
print(vendas)
print("\n== Cadastro de produtos ==")
print(produtos)

# ---------------------------------------------------------------------------
# 1. O merge básico
#    A receita é:
#
#        resultado = pd.merge(tabela_a, tabela_b, on="coluna_chave")
#
#    - tabela_a e tabela_b são as duas tabelas que quero juntar;
#    - on="produto" diz qual é a chave: a coluna que existe nas
#      duas e que serve para casar as linhas.
#
#    O pandas pega cada linha das vendas, procura o mesmo produto
#    no cadastro e cola as colunas de lá (categoria e preço) na
#    linha da venda.
# ---------------------------------------------------------------------------
vendas_completas = pd.merge(vendas, produtos, on="produto")

print("\n== Vendas depois do merge (com categoria e preço) ==")
print(vendas_completas)

# Repare em dois detalhes:
# - "caneta" aparece duas vezes nas vendas, e nas duas o merge
#   colou a mesma categoria e o mesmo preço. É assim mesmo: o
#   cadastro tem uma linha por produto, e ela pode ser reusada
#   em várias vendas.
# - As duas vendas de "caneta" ficaram juntas no resultado: o
#   merge padrão pode reordenar as linhas ao casar as chaves.
#   Se a ordem original importar, o how="left" do passo 3
#   preserva a ordem da tabela da esquerda.

# ---------------------------------------------------------------------------
# 2. Para que serve: agora dá para calcular e agrupar
#    Com o preço colado na venda, uso a coluna calculada do Dia 07
#    e o groupby do Dia 04 para responder a pergunta do começo:
#    "quanto rendeu cada categoria?"
# ---------------------------------------------------------------------------
vendas_completas["total_venda"] = (
    vendas_completas["quantidade"] * vendas_completas["preco_unitario"]
).round(2)

print("\n== Receita por categoria ==")
print(vendas_completas.groupby("categoria")["total_venda"].sum().sort_values(ascending=False))

# Sem o merge, essa conta era impossível: a tabela de vendas não
# tinha nem preço nem categoria. Juntar tabelas é o que destrava
# esse tipo de pergunta.

# ---------------------------------------------------------------------------
# 3. E quando um produto da venda não está no cadastro?
#    Isso acontece de verdade: vendeu-se algo que ninguém cadastrou,
#    ou o nome foi digitado diferente ("caneta azul" em vez de
#    "caneta"). O que o merge faz com essa linha?
#
#    Por padrão, ele DESCARTA a linha que não achou par do outro
#    lado. Isso é perigoso: a venda some da tabela sem aviso.
#
#    Para não perder nenhuma venda, uso how="left":
#
#        pd.merge(vendas, produtos, on="produto", how="left")
#
#    "left" quer dizer: mantenha TODAS as linhas da tabela da
#    esquerda (a primeira, vendas) e cole o que der do cadastro.
#    Onde não houver par, as colunas coladas ficam vazias (NaN,
#    o valor ausente do Dia 05) — e aí eu enxergo o problema em
#    vez de ele sumir em silêncio.
# ---------------------------------------------------------------------------
vendas_com_erro = pd.DataFrame(
    {
        "produto": ["caneta", "caneta azul", "caderno"],
        "quantidade": [5, 2, 4],
    }
)

print("\n== Merge padrão: a venda sem cadastro some ==")
print(pd.merge(vendas_com_erro, produtos, on="produto"))

print("\n== Merge com how='left': a venda fica, com NaN no lugar ==")
print(pd.merge(vendas_com_erro, produtos, on="produto", how="left"))

# Regra prática que vou guardar: quando a tabela principal é a de
# vendas (ou qualquer tabela de fatos, do que aconteceu), uso
# how="left" e depois confiro se apareceu algum NaN nas colunas
# que vieram do cadastro. NaN ali é sinal de cadastro faltando
# ou nome digitado diferente.

# ---------------------------------------------------------------------------
# Exercício final (~15 min)
# ---------------------------
# 1. Monte uma terceira tabelinha "estoque" com as colunas
#    "produto" e "estoque_atual" para os cinco produtos do
#    cadastro, com quantidades inventadas por você.
# 2. Faça o merge de vendas_completas com essa tabela de estoque
#    (chave: "produto") e imprima o resultado. Confira se cada
#    venda ganhou o estoque do produto certo.
# 3. Usando a tabela juntada, crie uma coluna "falta" que vale
#    True quando a quantidade vendida é maior que o estoque
#    atual (dica: vendas["quantidade"] > vendas["estoque_atual"],
#    do jeito que os filtros do Dia 02 comparavam colunas).
#    Filtre só as linhas em que falta é True: alguma venda não
#    cabia no estoque?
# 4. Desafio: repita o merge do passo 2 com how="left" depois de
#    apagar um produto da tabela de estoque. O que aparece nas
#    linhas desse produto? Como você descobriria, com isna() do
#    Dia 05, quantas linhas ficaram sem estoque?
#
# Escreva o código abaixo e rode o script para conferir.
# ---------------------------------------------------------------------------
