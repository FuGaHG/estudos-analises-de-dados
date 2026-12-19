"""
Dia 10 — pandas: lendo e salvando arquivos CSV
===============================================

Até aqui, eu digitava os dados direto no código, montando o
DataFrame na mão. Isso serviu para aprender, mas não é assim que
os dados chegam na vida real: eles vêm em ARQUIVOS — exportados
de um sistema, de uma planilha ou de um banco de dados.

O formato mais comum para isso é o CSV. CSV é a sigla de
"comma-separated values" (valores separados por vírgula). Ele é
um arquivo de texto puro, bem simples:

- cada LINHA do arquivo é uma linha da tabela;
- dentro da linha, as VÍRGULAS separam as colunas;
- a primeira linha é o CABEÇALHO: os nomes das colunas.

Exemplo de um CSV de vendas, do jeito que ele fica no arquivo:

    produto,quantidade
    caneta,10
    caderno,3

Só isso: texto. Qualquer programa abre um CSV, e é por isso que
ele é a "língua comum" para trocar tabelas entre sistemas.

Hoje vou aprender as duas operações básicas:

- SALVAR um DataFrame num arquivo CSV:  df.to_csv("arquivo.csv")
- LER um arquivo CSV para um DataFrame:  pd.read_csv("arquivo.csv")

Como ainda não tenho um arquivo de verdade para ler, o roteiro
é: primeiro crio a tabelinha de vendas da papelaria e salvo em
CSV; depois leio esse arquivo de volta e confiro se a tabela
voltou igual. Na prática, o passo de ler é o que vou usar todo
dia — o de salvar serve para entregar o resultado da análise.
"""

import pandas as pd

# A tabelinha de vendas que já conheço dos dias anteriores.
vendas = pd.DataFrame(
    {
        "produto": ["caneta", "caderno", "mochila", "caneta", "lapis"],
        "quantidade": [10, 3, 1, 25, 40],
    }
)

print("== Vendas (DataFrame montado no código) ==")
print(vendas)

# ---------------------------------------------------------------------------
# 1. Salvando em CSV com to_csv
#    A receita é:
#
#        df.to_csv("nome_do_arquivo.csv", index=False)
#
#    - "vendas.csv" é o nome do arquivo que será criado na pasta
#      onde o script está rodando;
#    - index=False é o detalhe importante: o índice é aquela
#      numeração 0, 1, 2... que o pandas mostra à esquerda da
#      tabela. Ele NÃO é uma coluna dos meus dados, então não
#      quero gravá-lo no arquivo. Sem o index=False, o CSV ganha
#      uma coluna extra sem nome, que depois volta como uma
#      coluna estranha ("Unnamed: 0") na hora de ler.
#
#    Regra prática: ao salvar CSV, quase sempre uso index=False.
# ---------------------------------------------------------------------------
vendas.to_csv("vendas.csv", index=False)

print("\nArquivo vendas.csv criado na pasta atual.")

# Para enxergar o que o CSV realmente é, abro o arquivo como
# texto comum (o open() do Python básico) e imprimo o conteúdo.
# Repare: cabeçalho na primeira linha, vírgulas separando as
# colunas e nenhum índice gravado.
with open("vendas.csv", encoding="utf-8") as arquivo:
    print("\n== Conteúdo cru do vendas.csv ==")
    print(arquivo.read())

# ---------------------------------------------------------------------------
# 2. Lendo o CSV de volta com read_csv
#    A receita é:
#
#        df = pd.read_csv("nome_do_arquivo.csv")
#
#    O pandas lê o texto, usa a primeira linha como nomes das
#    colunas e monta o DataFrame. Ele também tenta adivinhar o
#    tipo de cada coluna: "quantidade" só tem números inteiros,
#    então volta como número (int); "produto" é texto.
# ---------------------------------------------------------------------------
vendas_lidas = pd.read_csv("vendas.csv")

print("== Vendas lidas do arquivo ==")
print(vendas_lidas)

# dtypes mostra o tipo de cada coluna. Conferir isso depois de
# ler um arquivo é um hábito importante: se uma coluna de números
# voltar como texto, as contas com ela vão falhar ou sair erradas.
print("\n== Tipo de cada coluna (dtypes) ==")
print(vendas_lidas.dtypes)

# A tabela lida é um DataFrame normal: tudo o que aprendi até
# aqui funciona nela. Por exemplo, o total de itens vendidos:
print("\nTotal de itens vendidos:", vendas_lidas["quantidade"].sum())

# ---------------------------------------------------------------------------
# 3. Cuidado com o separador: nem todo CSV usa vírgula
#    No Brasil, o Excel costuma exportar CSV com PONTO E VÍRGULA
#    separando as colunas, porque aqui a vírgula já é usada como
#    separador decimal (2,50 em vez de 2.50). Um arquivo assim
#    fica:
#
#        produto;quantidade
#        caneta;10
#
#    Se eu ler esse arquivo com o read_csv padrão (que espera
#    vírgula), o pandas não encontra vírgula nenhuma e junta tudo
#    numa coluna só, chamada "produto;quantidade". É um erro
#    clássico — e silencioso, porque não dá erro, só vem torto.
#
#    A correção é avisar qual é o separador com sep=";":
#
#        df = pd.read_csv("arquivo.csv", sep=";")
#
#    Vou demonstrar salvando uma cópia com ponto e vírgula e
#    lendo das duas formas: errada e certa.
# ---------------------------------------------------------------------------
vendas.to_csv("vendas_ponto_e_virgula.csv", index=False, sep=";")

print("\n== Lendo o arquivo com ';' do jeito errado (sem sep) ==")
print(pd.read_csv("vendas_ponto_e_virgula.csv"))

print("\n== Lendo do jeito certo, com sep=';' ==")
print(pd.read_csv("vendas_ponto_e_virgula.csv", sep=";"))

# Resumo do dia:
# - CSV é texto puro: uma linha por registro, colunas separadas
#   por um separador, cabeçalho na primeira linha.
# - df.to_csv("arquivo.csv", index=False) salva sem gravar o
#   índice.
# - pd.read_csv("arquivo.csv") lê e monta o DataFrame, adivinhando
#   os tipos — confiro com dtypes.
# - Se o arquivo veio do Excel brasileiro, o separador pode ser
#   ";" e preciso passar sep=";" na leitura (e na gravação, se
#   quem for abrir usa Excel daqui).

# ---------------------------------------------------------------------------
# Exercício final (~15 min)
# ---------------------------
# 1. Monte o DataFrame "produtos" do Dia 09 (produto, categoria,
#    preco_unitario) e salve em "produtos.csv" com index=False.
#    Abra o arquivo como texto e confira o conteúdo cru.
# 2. Leia "vendas.csv" e "produtos.csv" com read_csv e faça o
#    merge dos dois pela coluna "produto" (Dia 09), criando a
#    coluna "total_venda" (Dia 07). Imprima o resultado.
# 3. Salve esse resultado em "vendas_completas.csv" e leia de
#    volta para confirmar que voltou igual, conferindo os
#    dtypes. Alguma coluna mudou de tipo no caminho?
# 4. Desafio: salve "vendas_completas.csv" também com sep=";"
#    (nomeie "vendas_completas_excel.csv"), como se fosse enviar
#    para alguém abrir no Excel brasileiro. Depois leia esse
#    arquivo sem passar o sep e observe o que acontece.
#
# Escreva o código abaixo e rode o script para conferir.
# ---------------------------------------------------------------------------
