# Dia 06 — Revisão: o que já sei fazer com pandas

Depois de cinco dias aprendendo comandos novos, hoje é dia de parar e
juntar tudo. Revisar não é "perder um dia": é o que transforma comando
decorado em ferramenta que eu lembro na hora de usar.

A ideia desta nota: uma pergunta típica de análise, respondida só com
o que já apareceu nos Dias 01 a 05 — sem nenhum comando novo.

## O mapa dos cinco dias

| Dia | Pergunta que aprendi a responder | Ferramentas |
|-----|----------------------------------|-------------|
| 01 | Como monto uma tabela e vejo um resumo dela? | `pd.DataFrame`, `head()`, `describe()` |
| 02 | Como pego só as linhas que interessam, na ordem que eu quero? | filtro com colchetes, `loc`, `iloc`, `sort_values()` |
| 03 | Quantas vezes cada valor aparece? | `value_counts()`, `unique()`, `nunique()` |
| 04 | Como somo ou tiro média separado por grupo? | `groupby()` com `sum()` e `mean()` |
| 05 | E quando falta valor na tabela? | `isna()`, `dropna()`, `fillna()` |

Um jeito de lembrar a ordem de trabalho com uma tabela nova:

1. **Olhar** a tabela (Dia 01) — quantas linhas, quais colunas, que tipo de valor tem em cada uma.
2. **Conferir os buracos** (Dia 05) — antes de qualquer conta.
3. **Contar e agrupar** (Dias 03 e 04) — para entender o que tem ali dentro.
4. **Filtrar e ordenar** (Dia 02) — para responder a pergunta específica.

## Juntando tudo num exemplo só

A mesma tabelinha de vendas dos dias anteriores, agora com um buraco
de propósito, para a revisão usar também o Dia 05:

```python
import pandas as pd

vendas = pd.DataFrame(
    {
        "produto": ["caneta", "caderno", "mochila", "caneta", "lapis", "caderno", "borracha", "mochila"],
        "categoria": ["papelaria", "papelaria", "acessorios", "papelaria", "papelaria", "papelaria", "papelaria", "acessorios"],
        "quantidade": [10, 3, 1, 25, None, 5, 12, 2],
        "preco_unitario": [2.50, 18.90, 129.90, 2.50, 1.20, 18.90, 3.00, 129.90],
        "canal": ["loja", "online", "loja", "online", "loja", None, "loja", "online"],
    }
)
```

### Passo 1 — olhar antes de mexer (Dia 01)

```python
print(vendas.head())      # primeiras linhas: a tabela "tem cara" do esperado?
print(vendas.describe())  # resumo das colunas de número: média, mínimo, máximo...
```

`describe()` resume só colunas numéricas. Se um máximo parecer absurdo
(ex.: preço 12990 em vez de 129,90), é sinal de erro de digitação na
origem — melhor descobrir aqui do que no relatório final.

### Passo 2 — conferir os buracos (Dia 05)

```python
print(vendas.isna().sum())  # quantos valores faltam em cada coluna
```

Aqui falta 1 quantidade e 1 canal. Decisão de hoje: preencher a
quantidade com 0 seria inventar que nada foi vendido; para as contas
desta revisão, vou **remover só a linha sem quantidade** e preencher
o canal com `"desconhecido"`, que deixa claro que não sabemos:

```python
vendas = vendas.dropna(subset=["quantidade"]).copy()
vendas["canal"] = vendas["canal"].fillna("desconhecido")
```

Repare que `dropna` e `fillna` devolvem tabela nova — por isso o
resultado é guardado de volta em `vendas`. Sem guardar, nada muda.

### Passo 3 — contar e agrupar (Dias 03 e 04)

```python
print(vendas["canal"].value_counts())        # quantas vendas por canal
print(vendas["produto"].nunique())           # quantos produtos diferentes existem
print(vendas.groupby("categoria")["quantidade"].sum())   # itens vendidos por categoria
print(vendas.groupby("canal")["quantidade"].mean())      # média de itens por venda, por canal
```

Diferença que vale guardar: `value_counts()` conta **linhas** (quantas
vezes o valor aparece); `groupby(...).sum()` soma **os números** de
outra coluna dentro de cada grupo. "Quantas vendas online?" é
`value_counts`; "quantos itens saíram pelo online?" é `groupby` + soma.

### Passo 4 — filtrar e ordenar para responder (Dia 02)

Pergunta final: quais foram as vendas de papelaria com mais de
5 itens, da maior para a menor?

```python
papelaria_grande = vendas[
    (vendas["categoria"] == "papelaria") & (vendas["quantidade"] > 5)
].sort_values("quantidade", ascending=False)

print(papelaria_grande)
```

O `&` junta as duas condições ("e"): a linha precisa passar nas duas.
Cada condição vai entre parênteses — sem eles, o pandas se confunde
com a ordem das operações e dá erro.

## Erros que já sei reconhecer

- **Esquecer de guardar o resultado**: `vendas.dropna()` sozinho não
  muda `vendas`. Quase toda ferramenta do pandas devolve uma cópia nova.
- **Confundir contar linhas com somar valores**: `value_counts` ×
  `groupby().sum()` (passo 3 acima).
- **Filtrar sem parênteses** ao juntar condições com `&` ou `|`.
- **Fazer conta sem olhar os buracos**: média e soma ignoram `NaN` em
  silêncio, e o resultado pode enganar (Dia 05).

## Exercício de revisão (~15 min)

Sem olhar os scripts dos dias anteriores, tente responder usando a
tabela `vendas` acima (depois do passo 2):

1. Quantas vendas foram feitas na loja? (dica: Dia 03)
2. Qual categoria vendeu mais itens no total? (dica: Dia 04)
3. Mostre só as vendas online, ordenadas da maior quantidade para a
   menor. (dica: Dia 02)
4. Qual é o preço médio dos produtos de papelaria? Cuidado: média de
   `preco_unitario` por linha não é o mesmo que média ponderada pela
   quantidade — por hoje, só a média simples, mas anote a diferença.

Se travar em algum, volte ao arquivo daquele dia, releia só a parte
que falta e tente de novo. É assim que a revisão funciona.
