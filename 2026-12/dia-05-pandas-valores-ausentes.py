"""
Dia 05 — pandas: valores ausentes (encontrar, remover e preencher)
====================================================================

Até aqui, nossas tabelas estavam "perfeitas": toda célula tinha um
valor. Na vida real não é assim. Falta o preço de um produto, a
quantidade não foi registrada, o canal ficou em branco...

No pandas, um valor que falta é chamado de NaN (do inglês
"Not a Number", ou seja, "não é um número"). Ele aparece na tela
como NaN e significa: "aqui deveria ter um valor, mas não tem".

Isso importa porque conta com buraco dá resultado errado ou
incompleto: somar uma coluna com NaN ignora o buraco em silêncio,
e tirar a média sem perceber os buracos pode enganar.

Hoje vamos aprender três perguntas, nesta ordem:

1. ONDE estão os buracos?      -> isna()
2. Posso REMOVER as linhas?    -> dropna()
3. Posso PREENCHER o buraco?   -> fillna()

Regra de bolso: primeiro encontre e conte os buracos. Só depois
decida o que fazer com eles — nunca apague dado sem olhar antes.
"""

import pandas as pd

# Mesma base dos dias anteriores, mas agora com alguns buracos:
# repare no None (o "nada" do Python) em quantidade e em canal.
# Na coluna de números o buraco aparece como NaN; na de texto ele
# continua aparecendo como None — mas para o pandas os dois são
# "valor ausente", e as ferramentas de hoje tratam os dois igual.
vendas = pd.DataFrame(
    {
        "produto": ["caneta", "caderno", "mochila", "caneta", "lapis", "caderno", "borracha", "mochila"],
        "categoria": ["papelaria", "papelaria", "acessorios", "papelaria", "papelaria", "papelaria", "papelaria", "acessorios"],
        "quantidade": [10, 3, 1, 25, None, 5, 12, 2],
        "preco_unitario": [2.50, 18.90, 129.90, 2.50, 1.20, 18.90, 3.00, 129.90],
        "canal": ["loja", "online", "loja", "online", "loja", None, "loja", "online"],
    }
)

print("== Tabela com buracos (procure os NaN) ==")
print(vendas)

# ---------------------------------------------------------------------------
# 1. isna(): onde estão os buracos?
#    "isna" é "is NA" = "é ausente?". Ele devolve True (verdadeiro)
#    onde falta valor e False onde está tudo certo.
#    Somando os True de cada coluna com .sum(), contamos os buracos
#    por coluna — porque no Python True vale 1 e False vale 0.
# ---------------------------------------------------------------------------
print("\n== Quantos valores faltam em cada coluna? ==")
print(vendas.isna().sum())

# Para ver só as linhas com buraco, usamos o filtro do Dia 02:
# .any(axis=1) quer dizer "algum True nesta linha?" (axis=1 = por linha).
print("\n== Linhas que têm algum buraco ==")
print(vendas[vendas.isna().any(axis=1)])

# ---------------------------------------------------------------------------
# 2. dropna(): remover linhas com buraco
#    "drop" é descartar, então dropna = descartar os ausentes.
#    Sem argumentos, ele remove qualquer linha que tenha pelo menos
#    um NaN. Repare: a tabela original NÃO muda — o dropna() devolve
#    uma tabela nova, e a gente guarda o resultado numa variável.
#    Cuidado: aqui perderíamos 2 vendas inteiras por causa de
#    1 célula faltando em cada uma. Nem sempre vale a pena.
# ---------------------------------------------------------------------------
print("\n== Depois do dropna(): só linhas completas ==")
vendas_completas = vendas.dropna()
print(vendas_completas)

# Dá para ser mais específico: subset diz em quais colunas olhar.
# Aqui só removemos se faltar a quantidade (o canal em branco fica).
print("\n== dropna olhando só a coluna quantidade ==")
print(vendas.dropna(subset=["quantidade"]))

# ---------------------------------------------------------------------------
# 3. fillna(): preencher o buraco com um valor escolhido
#    "fill" é preencher. Em vez de jogar a linha fora, colocamos um
#    valor no lugar do NaN. A escolha precisa fazer sentido:
#    - quantidade faltando -> 0? Ou a média das outras quantidades?
#    - canal faltando -> "desconhecido" deixa claro que não sabemos.
#    Preencher com a média é comum, mas é uma estimativa, não um fato:
#    quem lê o relatório precisa saber que aquele número foi chutado.
# ---------------------------------------------------------------------------
print("\n== fillna: quantidade com 0 e canal com 'desconhecido' ==")
vendas_preenchidas = vendas.copy()  # copy() = cópia, para não mexer no original
vendas_preenchidas["quantidade"] = vendas_preenchidas["quantidade"].fillna(0)
vendas_preenchidas["canal"] = vendas_preenchidas["canal"].fillna("desconhecido")
print(vendas_preenchidas)
print("\nBuracos restantes por coluna:")
print(vendas_preenchidas.isna().sum())

# ---------------------------------------------------------------------------
# Exercício final (~15 min)
# ---------------------------
# 1. Quantas linhas a tabela perde com vendas.dropna()? E com
#    dropna(subset=["canal"])? Rode e compare os tamanhos com len().
# 2. Preencha a quantidade faltante com a MÉDIA da coluna em vez de 0:
#    vendas["quantidade"].fillna(vendas["quantidade"].mean())
#    O resultado faz sentido para "quantidade de itens"? Por quê?
# 3. Depois de preencher o canal com "desconhecido", use o value_counts()
#    do Dia 03 na coluna canal. O que muda em relação a contar com NaN?
#
# Escreva o código abaixo e rode o script para conferir.
# ---------------------------------------------------------------------------
