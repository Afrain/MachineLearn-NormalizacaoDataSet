# Relatorio do Dataset Normalizado

Este documento descreve o arquivo `DataSet_Normalizado2.csv`, gerado pelo script `Normalizar_dados.py` a partir do dataset bruto `dados/DataSet_bruto.csv`.

O objetivo do dataset normalizado e deixar os dados em formato numerico e padronizado para analises estatisticas e modelos de machine learning.

## Visao geral

- Arquivo documentado: `DataSet_Normalizado2.csv`
- Separador do CSV: `;`
- Quantidade de registros: 100
- Quantidade de colunas: 29
- Valores nulos no arquivo normalizado: nao foram encontrados nas colunas finais
- Colunas categoricas convertidas para numeros: `Sexo`, `Profissao`, `Estado Civil`, `Cidade Natal`, `Cidade Atual`, `Grau de Escolaridade`, `Filhos`
- Coluna removida apos tratamento: `Data de Nascimento`
- Coluna criada: `Idade`

## Dicionario de dados

| Campo | Tipo no CSV | Descricao | Interpretacao dos valores |
|---|---:|---|---|
| `Sexo` | inteiro | Sexo da pessoa, convertido para codigo numerico. | `0` = masculino/homem; `1` = feminino/mulher. |
| `Renda` | decimal | Renda numerica tratada e depois normalizada com `RobustScaler`. | Nao representa mais o valor em reais. Valores menores indicam renda abaixo da referencia central do conjunto; valores maiores indicam renda acima. |
| `Grau de Escolaridade` | inteiro | Nivel de escolaridade convertido para escala ordinal. | `1` = fundamental; `2` = ensino medio/superior/tecnologo conforme script atual; `3` = MBA/pos-graduacao; `4` = mestrado; `5` = doutorado. |
| `Filhos` | inteiro | Quantidade de filhos. | Numero de filhos, variando de `0` a `6` neste dataset. |
| `Idade` | inteiro | Idade calculada a partir da data de nascimento. | Idade em anos completos na data em que o script foi executado. |

## Campos de profissao

A coluna original `Profissao` foi agrupada em areas profissionais e depois transformada em colunas binarias por One-Hot Encoding.

Em cada coluna abaixo:

- `1` = a pessoa pertence a essa area profissional
- `0` = a pessoa nao pertence a essa area profissional

| Campo | Descricao |
|---|---|
| `Area_profissao_autonomo` | Profissao agrupada como autonomo. |
| `Area_profissao_comercial` | Profissao agrupada como comercial. |
| `Area_profissao_construcao_civil` | Profissao agrupada como construcao civil. |
| `Area_profissao_educacao` | Profissao agrupada como educacao. |
| `Area_profissao_financeiro` | Profissao agrupada como financeiro. |
| `Area_profissao_juridico` | Profissao agrupada como juridico. |
| `Area_profissao_negocios` | Profissao agrupada como negocios. |
| `Area_profissao_saude` | Profissao agrupada como saude. |
| `Area_profissao_tecnologia` | Profissao agrupada como tecnologia. |
| `Area_profissao_transporte` | Profissao agrupada como transporte. |

### Mapeamento de profissoes para areas

| Profissao original normalizada | Area final |
|---|---|
| Analista de dados, Programador, Designer, Tecnico em TI, Desenvolvedor | tecnologia |
| Pedreiro, Eletricista, Engenheiro, Arquiteto | construcao_civil |
| Medico, Enfermeira, Farmaceutico | saude |
| Contador | financeiro |
| Professor | educacao |
| Advogada | juridico |
| Motorista | transporte |
| Vendedor | comercial |
| Empresario | negocios |
| Autonomo | autonomo |

## Campos de estado civil

A coluna original `Estado Civil` foi padronizada e depois transformada em colunas binarias por One-Hot Encoding.

Em cada coluna abaixo:

- `1` = a pessoa possui esse estado civil
- `0` = a pessoa nao possui esse estado civil

| Campo | Descricao |
|---|---|
| `Estado_Civil_casado(a)` | Pessoa casada. Tambem recebe o codigo original `C`. |
| `Estado_Civil_divorciado(a)` | Pessoa divorciada. |
| `Estado_Civil_separado(a)` | Pessoa separada. Tambem recebe o codigo original `S`, conforme o script atual. |
| `Estado_Civil_solteiro(a)` | Pessoa solteira. |
| `Estado_Civil_uniao_estavel` | Pessoa em uniao estavel. |
| `Estado_Civil_viuvo(a)` | Pessoa viuva ou viuvo. |

## Campos de regiao natal

A coluna original `Cidade Natal` foi convertida para regiao e depois transformada em colunas binarias por One-Hot Encoding.

Em cada coluna:

- `1` = a cidade natal pertence a essa regiao
- `0` = a cidade natal nao pertence a essa regiao

| Campo | Descricao |
|---|---|
| `Regiao_natal_centro_oeste` | Cidade natal na regiao centro-oeste. |
| `Regiao_natal_norte` | Cidade natal na regiao norte. |
| `Regiao_natal_sudeste` | Cidade natal na regiao sudeste. |
| `Regiao_natal_sul` | Cidade natal na regiao sul. |

## Campos de regiao atual

A coluna original `Cidade Atual` foi convertida para regiao e depois transformada em colunas binarias por One-Hot Encoding.

Em cada coluna:

- `1` = a cidade atual pertence a essa regiao
- `0` = a cidade atual nao pertence a essa regiao

| Campo | Descricao |
|---|---|
| `Regiao_atual_centro_oeste` | Cidade atual na regiao centro-oeste. |
| `Regiao_atual_norte` | Cidade atual na regiao norte. |
| `Regiao_atual_sudeste` | Cidade atual na regiao sudeste. |
| `Regiao_atual_sul` | Cidade atual na regiao sul. |

## Mapeamento de cidades para regioes

| Cidade original normalizada | Regiao final |
|---|---|
| Goiania, Aparecida de Goiania, Senador Canedo, Anapolis, Catalao, Rio Verde, Trindade, Formosa, Luziania, Brasilia | centro_oeste |
| Palmas | norte |
| Sao Paulo, Campinas, Belo Horizonte | sudeste |
| Curitiba | sul |

## Como interpretar One-Hot Encoding

As colunas de profissao, estado civil e regiao usam codificacao binaria. Isso significa que uma unica informacao original foi separada em varias colunas.

Exemplo:

| `Area_profissao_tecnologia` | `Area_profissao_saude` | Interpretacao |
|---:|---:|---|
| `1` | `0` | A pessoa pertence a area de tecnologia. |
| `0` | `1` | A pessoa pertence a area de saude. |
| `0` | `0` | A pessoa pertence a outra area representada em outra coluna. |

## Observacoes importantes

- A coluna `Renda` foi normalizada com `RobustScaler`, portanto nao deve ser lida como valor monetario em reais.
- A idade depende da data de execucao do script. Se o script for executado novamente em outra data, alguns valores de `Idade` podem mudar.
- O script atual mapeia `Superior Incompleto`, `Superior Completo` e `Tecnologo` como `2`, junto com ensino medio. Caso a intencao seja representar uma hierarquia academica mais detalhada, vale revisar esse mapeamento.
- O script atual mapeia o codigo `S` de estado civil para `separado(a)`. Caso `S` represente `solteiro(a)` no dataset original, esse ponto tambem deve ser revisado.
- As colunas geradas por One-Hot Encoding devem ser usadas em conjunto. Por exemplo, para saber a regiao atual, verifique qual coluna `Regiao_atual_*` possui valor `1`.

## Resumo dos valores encontrados

| Grupo | Valores encontrados no dataset normalizado |
|---|---|
| `Sexo` | `0`, `1` |
| `Renda` | valores decimais normalizados entre aproximadamente `-1.02` e `0.86` |
| `Grau de Escolaridade` | `1`, `2`, `3`, `4`, `5` |
| `Filhos` | de `0` a `6` |
| `Idade` | de `20` a `60` anos |
| Profissao | 10 areas profissionais em colunas binarias |
| Estado civil | 6 categorias em colunas binarias |
| Regiao natal | 4 regioes em colunas binarias |
| Regiao atual | 4 regioes em colunas binarias |
