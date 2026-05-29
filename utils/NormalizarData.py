import numpy as np
import pandas as pd

from datetime import datetime
from unidecode import unidecode

# Normalizando a coluna Data de Nascimento para o formato YYYY-MM-DD
def normalizar_data(data):
    data = str(data).strip()

    formatos = [
        "%d-%m-%Y",
        "%d/%m/%Y",
        "%Y-%m-%d",
        "%Y/%m/%d",
        "%Y%m%d",
        "%d%m%Y",
        "%m-%d-%Y",
        "%m/%d/%Y"
    ]

    for formato in formatos:
        dataNova = pd.to_datetime(data, format=formato, errors="coerce")

        if not pd.isna(dataNova):
            return dataNova.strftime("%Y-%m-%d")

    return np.nan

def normalizar_sexo(sexo):
    formatos = {
        "Masculino" : 0,
        "Homem": 0,
        "Masc.": 0,
        "M" :0,
        "Feminino": 1,
        "Mulher": 1,
        "Fem.": 1,
        "F" : 1
    }

    return formatos.get(sexo)

def retorna_idade(data_nascimento) -> int:
    if pd.isna(data_nascimento):
        return None
    
    data_nascimento = pd.to_datetime(data_nascimento, errors="coerce", dayfirst=True)

    if pd.isna(data_nascimento):
        return None
    data_atual = datetime.now()
    return  data_atual.year - data_nascimento.year - ((data_atual.month, data_atual.day) < (data_nascimento.month, data_nascimento.day))

def normalizar_renda(renda) -> float:
    if pd.isna(renda):
        return None
    
    renda = str(renda).replace("R$" , "")

    if "," in renda and "." in renda:
        if renda.find(".") < renda.find(","):
            renda = renda.replace("." , "").replace("," , ".")
        else:
            renda = renda.replace(",", "")
    elif "," in renda:
        renda = renda.replace("," , ".")

    renda = float(renda)

    return round(renda, 2)
    
def normalizar_profissao(profissao) -> str:
    if pd.isna(profissao):
        return None

    #Retirando espaços em branco e deixando palavra em caixa ALTA
    profissao = str(profissao).strip().lower()

    #Limpa os acentos e caracteres especiais
    profissao = unidecode(profissao)

    mapeamento = {
        "analista de dados": "tecnologia",
        "programador": "tecnologia",
        "designer": "tecnologia",
        "tecnico em ti": "tecnologia",
        "desenvolvedor": "tecnologia",
        "pedreiro": "construcao_civil",
        "eletricista": "construcao_civil",
        "engenheiro": "construcao_civil",
        "arquiteto": "construcao_civil",
        "medico": "saude",
        "enfermeira": "saude",
        "farmaceutico": "saude",
        "contador": "financeiro",
        "professor": "educacao",
        "advogada": "juridico",
        "motorista": "transporte",
        "vendedor": "comercial",
        "empresario": "negocios",
        "autonomo": "autonomo"
    }

    return str(mapeamento.get(profissao.lower()))

def normalizar_estado_civil(estado_civil) -> str:
    if pd.isna(estado_civil):
        return None
    
    estado_civil = str(estado_civil).strip().lower()

    estado_civil = unidecode(estado_civil)

    mapeamento = {
        "viuva": "viuvo(a)",
        "viuvo": "viuvo(a)",
        "divorciada": "divorciado(a)",
        "divorciado": "divorciado(a)",
        "solteiro": "solteiro(a)",
        "solteira": "solteiro(a)",
        "separado": "separado(a)",
        "separada": "separado(a)",
        "casado": "casado(a)",
        "casada": "casado(a)",
        "c": "casado(a)",
        "s": "separado(a)",
        "uniao estavel": "uniao_estavel"
    }

    return str(mapeamento.get(estado_civil.lower()))

def normalizar_nome_cidade(nome_cidade) -> str:
    if pd.isna(nome_cidade):
        return None
    
    nome_cidade = (
        unidecode(str(nome_cidade))
        .lower()
        .strip()
    )

    mapeamento = {
        "goiania": "centro_oeste",
        "aparecida de goiania": "centro_oeste",
        "senador canedo": "centro_oeste",
        "anapolis": "centro_oeste",
        "catalao": "centro_oeste",
        "rio verde": "centro_oeste",
        "trindade": "centro_oeste",
        "formosa": "centro_oeste",
        "luziania": "centro_oeste",
        "brasilia": "centro_oeste",
        "palmas": "norte",
        "sao paulo": "sudeste",
        "campinas": "sudeste",
        "belo horizonte": "sudeste",
        "curitiba": "sul"
    }

    return str(mapeamento.get(nome_cidade))

def normalizar_grau_escolaridade(grau_escolaridade) -> int:
    
    if pd.isna(grau_escolaridade):
        return None
    
    grau_escolaridade = (
        unidecode(str(grau_escolaridade))
        .strip()
        .lower()
    )

    mapeamento = {
        "fundamental incompleto": 1,
        "fundamental completo": 1,
        "ensino medio": 2,
        "medio completo": 2,
        "2o grau": 2,
        "2º grau": 2,
        "superior incompleto": 2,
        "superior completo": 2,
        "tecnologo": 2,
        "mba": 3,
        "pos-graduacao": 3,
        "pos graduacao": 3,
        "mestrado": 4,
        "doutorado": 5
    }

    return mapeamento.get(grau_escolaridade)

def normalizar_filhos(quantidade_filhos) -> int:
    
    if pd.isna(quantidade_filhos):
        return None
    
    quantidade_filhos = (
        unidecode(str(quantidade_filhos))
        .strip()
        .lower()
    )

    mapeamento = {
        "0" : "0",
        "nenhum" : "0",
        "sem filho" : "0",
        "sem filhos" : "0",
        "0" : "0",
        "0 filho" : "0",
        "0 filhos" : "0",
        "1" : "1",
        "1 filho" : "1",
        "1 filhos" : "1",
        "dois" : "2",
        "2" : "2",
        "2 filho" : "2",
        "2 filhos" : "2",
        "3" : "3",
        "3 filho" : "3",
        "3 filhos" : "3",
        "4" : "4",
        "4 filho" : "4",
        "4 filhos" : "4",
        "5" : "5",
        "5 filho" : "5",
        "5 filhos" : "5",
        "6" : "6",
        "6 filho" : "6",
        "6 filhos" : "6",
    }

    return mapeamento.get(quantidade_filhos)

