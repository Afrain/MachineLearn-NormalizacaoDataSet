# Projeto de Normalizacao de Dados

Este projeto realiza a normalizacao de um dataset bruto com dados pessoais, profissionais e socioeconomicos, preparando as informacoes para analises estatisticas e modelos de machine learning.

## Estrutura do projeto

| Caminho | Descricao |
|---|---|
| `dados/DataSet_bruto.csv` | Dataset original usado como entrada. |
| `Normalizar_dados.py` | Script principal de normalizacao. |
| `utils/NormalizarData.py` | Funcoes auxiliares para padronizar campos como sexo, renda, datas, profissao, estado civil, cidades, escolaridade e filhos. |
| `DataSet_Normalizado2.csv` | Dataset final normalizado gerado pelo script. |
| `RELATORIO_DATASET_NORMALIZADO.md` | Relatorio explicando os campos, tipos e codificacoes do dataset normalizado. |
| `requirements.txt` | Dependencias Python do projeto. |

## Dependencias

O projeto utiliza:

- `pandas`
- `numpy`
- `scikit-learn`
- `Unidecode`

Para instalar:

```bash
pip install -r requirements.txt
```

## Como executar

Execute o script principal a partir da pasta raiz do projeto:

```bash
python Normalizar_dados.py
```

Ao final da execucao, o arquivo normalizado sera gerado como:

```text
DataSet_Normalizado2.csv
```

## Principais transformacoes

- `Sexo`: convertido para codigo numerico, sendo `0` masculino/homem e `1` feminino/mulher.
- `Data de Nascimento`: padronizada, convertida para `Idade` e removida do dataset final.
- `Renda`: convertida para numero decimal e normalizada com `RobustScaler`.
- `Profissao`: agrupada em areas profissionais e convertida com One-Hot Encoding.
- `Estado Civil`: padronizado e convertido com One-Hot Encoding.
- `Cidade Natal` e `Cidade Atual`: convertidas para regioes e codificadas com One-Hot Encoding.
- `Grau de Escolaridade`: convertido para escala numerica.
- `Filhos`: convertido para quantidade numerica.

## Relatorio do dataset

Para entender o significado de cada coluna do dataset final, consulte:

```text
RELATORIO_DATASET_NORMALIZADO.md
```

Esse relatorio funciona como um dicionario de dados para orientar quem for utilizar o arquivo normalizado.
