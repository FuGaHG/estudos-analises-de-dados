"""
Dia 11 — pandas: limpando textos com .str
==========================================

No Dia 10 aprendi a ler um CSV. O problema é que, na vida real, o
arquivo raramente vem arrumadinho. Um problema muito comum é o
mesmo produto escrito de jeitos diferentes:

    "Caneta", "caneta ", " CANETA"

Para uma pessoa, é tudo caneta. Para o pandas, são três textos
DIFERENTES — porque ele compara letra por letra, incluindo
maiúsculas e espaços. O estrago aparece quando eu conto ou
agrupo: o value_counts (Dia 03) e o groupby (Dia 04) tratam
cada grafia como um produto separado, e o total sai dividido.

Neste dia vou aprender a limpar uma coluna de texto usando o .str.
O .str é uma "porta de entrada" para métodos de texto de uma
coluna inteira de uma vez. A receita geral é:

    df["coluna"].str.metodo()

Vou usar dois métodos simples:

- .str.strip()  -> tira os espaços do começo e do fim
                   (" caneta " vira "caneta")
- .str.lower()  -> passa tudo para minúsculas
                   ("CANETA" vira "caneta")

Combinando os dois, as três grafias acima viram uma só.
"""

import pandas as pd

# Vendas da papelaria, do jeito bagunçado que um arquivo real
# poderia trazer: maiúsculas misturadas e espaços sobrando.
vendas = pd.DataFrame(
    {
        "produto": ["Caneta", "caneta ", " CANETA", "Caderno", "caderno", "lapis"],
        "quantidade": [10, 5, 3, 2, 4, 40],
    }
)

print("== Vendas como vieram ==")
print(vendas)

# ---------------------------------------------------------------------------
# 1. O problema aparecendo na contagem
#    value_counts conta quantas vezes cada valor aparece. Repare
#    que "Caneta", "caneta " e " CANETA" aparecem como três
#    produtos diferentes, cada um com 1 registro — quando na
#    verdade são 3 registros de caneta.
# ---------------------------------------------------------------------------
print("\n== Contagem ANTES da limpeza (value_counts) ==")
print(vendas["produto"].value_counts())

# ---------------------------------------------------------------------------
# 2. Limpando a coluna com .str.strip() e .str.lower()
#    Leio a linha da direita para a esquerda, em etapas:
#
#        vendas["produto"]            -> a coluna de textos
#        .str.strip()                 -> tira espaços das pontas
#        .str.lower()                 -> tudo minúsculo
#
#    O resultado é uma coluna nova, já limpa. Para guardar, eu
#    atribuo de volta à mesma coluna com o sinal de "=".
#    (Sem essa atribuição, a limpeza é calculada e jogada fora,
#    igual acontecia com as colunas calculadas do Dia 07.)
# ---------------------------------------------------------------------------
vendas["produto"] = vendas["produto"].str.strip().str.lower()

print("\n== Vendas depois da limpeza ==")
print(vendas)

print("\n== Contagem DEPOIS da limpeza ==")
print(vendas["produto"].value_counts())

# Agora sim: caneta aparece com 3 registros e caderno com 2.

# ---------------------------------------------------------------------------
# 3. Por que isso importa: o groupby passa a somar certo
#    Somando a quantidade por produto (Dia 04), antes da limpeza
#    a caneta ficaria dividida em três linhas (10, 5 e 3).
#    Depois da limpeza, é uma linha só: 10 + 5 + 3 = 18.
# ---------------------------------------------------------------------------
total_por_produto = vendas.groupby("produto")["quantidade"].sum()

print("\n== Quantidade total por produto (groupby) ==")
print(total_por_produto)

# ---------------------------------------------------------------------------
# 4. Um limite honesto dessa limpeza
#    strip + lower resolve espaços e maiúsculas, mas NÃO resolve
#    acento nem erro de digitação: "lapis" e "lápis" continuam
#    sendo textos diferentes para o pandas, e "canetta" também.
#    Limpar texto de verdade é um trabalho maior; por hoje,
#    esses dois métodos já resolvem o caso mais comum.
# ---------------------------------------------------------------------------

# Resumo do dia:
# - Para o pandas, "Caneta", "caneta " e " CANETA" são três
#   valores diferentes, e isso quebra value_counts e groupby.
# - df["coluna"].str é a porta para métodos de texto da coluna.
# - .str.strip() tira espaços das pontas; .str.lower() deixa
#   tudo minúsculo. Dá para encadear os dois.
# - Preciso atribuir o resultado de volta à coluna para guardar.
# - Acento e erro de digitação continuam sendo problema à parte.

# ---------------------------------------------------------------------------
# Exercício final (~15 min)
# ---------------------------
# 1. Monte um DataFrame "clientes" com uma coluna "cidade" com
#    grafias bagunçadas da mesma cidade (ex.: "Rio de Janeiro",
#    " rio de janeiro", "RIO DE JANEIRO") e outra cidade qualquer,
#    mais uma coluna "compras" com números.
# 2. Imprima o value_counts de "cidade" antes da limpeza e
#    observe a divisão.
# 3. Limpe a coluna com .str.strip().str.lower(), atribuindo de
#    volta, e imprima o value_counts de novo.
# 4. Some as compras por cidade com groupby e confira se o total
#    da cidade repetida juntou numa linha só.
#
# Escreva o código abaixo e rode o script para conferir.
# ---------------------------------------------------------------------------
