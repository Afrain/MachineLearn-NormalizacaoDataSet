import pandas as pd
from sklearn.preprocessing import RobustScaler
from utils.NormalizarData import *

df = pd.read_csv('./dados/DataSet_bruto.csv')
df.to_csv(
    r"C:\Users\afrain.calixto\Desktop\POS Graduação IA\2 - Machine Learn\Projeto\DataSet_Bruto1.csv",
    sep=";",
    encoding="utf-8-sig",
    index=False
)

#--------------------------COLUNA SEXO----------------------------
# Normalizando a coluna Sexo
#0 - Masculino, 1 - Feminino
df["Sexo"] = df["Sexo"].apply(normalizar_sexo)

#-------------------COLUNA DATA DE NASCIMENTO---------------------

#Deixando a data de nascimento no mesmo formato: yyyy-mm-dd
df["Data de Nascimento"] = df["Data de Nascimento"].apply(normalizar_data)

#Transformar a data de nascimento em Idade
df["Idade"] = df["Data de Nascimento"].apply(retorna_idade)

#Excluo a coluna data de nascimento
df = df.drop(
    columns=["Data de Nascimento"]
)

#-------------------------COLUNA RENDA----------------------------
#Normaliza data retirando R$, e colocando no padrão com 2 casas decimais
df["Renda"] = df["Renda"].apply(normalizar_renda)

#Normalizando renda entre -1 e 1
scaler = RobustScaler()
df["Renda"] = scaler.fit_transform(df[["Renda"]])

#-----------------------COLUNA PROFISSÃO--------------------------
#Pegando todas as prifissões e transformando-as em Area profissão
df["Area_profissao"] = df["Profissao"].apply(normalizar_profissao)

#One-Hot Encoding
df = pd.get_dummies(
    df,
    columns=["Area_profissao"],
    dtype=int
)

#Excluindo a coluna profissão
df = df.drop(
    columns=["Profissao"]
)

#----------------------COLUNA ESTADO CIVIL-------------------------

#Retornando estados cívil normalizados ex. casado ou casada retorna casado(a)
df["Estado_Civil"] = df["Estado Civil"].apply(normalizar_estado_civil)

#One-Hot Encoding
df = pd.get_dummies(
    df,
    columns=["Estado_Civil"],
    dtype=int
)

#Excluindo a coluna estado civil
df = df.drop(
    columns=["Estado Civil"]
)

#----------------------COLUNA CIDADE NATAL-------------------------
#Transformo cidades em regiões
df["Regiao_natal"] = df["Cidade Natal"].apply(normalizar_nome_cidade)

#One-Hot Encoding
df = pd.get_dummies(
    df,
    columns=["Regiao_natal"],
    dtype=int
)

#Excluindo coluna Cidade Natal
df = df.drop(
    columns=["Cidade Natal"]
)

#----------------------COLUNA CIDADE ATUAL-------------------------

#Retornando a região da cidade natal e criando a coluna Regiao_atual
df["Regiao_atual"] = df["Cidade Atual"].apply(normalizar_nome_cidade)

#One-Hot Encoding
df = pd.get_dummies(
    df,
    columns=["Regiao_atual"],
    dtype=int
)

#Excluindo coluna Cidade Atual
df = df.drop(
    columns=["Cidade Atual"]
)

#--------------------COLUNA GRAU ESCOLARIDADE-----------------------

#Normalizando o grau de escolaridade retornando de 1 à 5, a depender do nível de escolaridade
df["Grau de Escolaridade"] = df["Grau de Escolaridade"].apply(normalizar_grau_escolaridade)

#-------------------------COLUNA FILHOS---------------------------

#Retornando a quantidade de filhos
df["Filhos"] = df["Filhos"].apply(normalizar_filhos)

print(df)

#Gerar planilha CSV normalizada

df.to_csv(
    r"C:\Users\afrain.calixto\Desktop\POS Graduação IA\2 - Machine Learn\Projeto\DataSet_Normalizado2.csv",
    sep=";",
    encoding="utf-8-sig",
    index=False
)