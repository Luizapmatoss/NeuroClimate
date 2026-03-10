# NeuroClimate

NeuroClimate é um projeto experimental desenvolvido para investigar possíveis relações entre **tempo de reação humano** e **condições ambientais** utilizando dados meteorológicos fornecidos pela API da NASA.

O sistema realiza testes de tempo de reação com usuários e correlaciona esses dados com variáveis ambientais como temperatura, umidade, radiação solar, velocidade do vento e pressão atmosférica.

Este projeto foi desenvolvido como trabalho acadêmico na disciplina de **Estrutura de Dados**.

---

## Objetivo

O objetivo do projeto é desenvolver um sistema capaz de:

- medir o tempo de reação humano
- coletar dados ambientais automaticamente
- armazenar e organizar os dados coletados
- realizar análise estatística dos resultados

A longo prazo, o projeto pretende investigar se **fatores ambientais podem influenciar o desempenho cognitivo humano**.

---

## Arquitetura do Sistema

O sistema foi desenvolvido em Python e possui uma arquitetura modular.

Fluxo geral do sistema:

Usuário  
↓  
Teste de tempo de reação  
↓  
Coleta do tempo em milissegundos  
↓  
Consulta à API da NASA  
↓  
Coleta de dados ambientais  
↓  
Armazenamento no banco de dados  
↓  
Análise estatística  

---

## Estrutura do Projeto

NeuroClimate
│
├── main.py
├── experiment.py
├── analysis.py
├── nasa_api.py
├── database.py
├── cognitive_data.db
└── README.md

### main.py
Arquivo principal do sistema. Responsável por integrar todos os módulos do projeto.

### experiment.py
Responsável pela execução do teste de tempo de reação.

O sistema:
- aguarda um tempo aleatório
- solicita que o usuário pressione ENTER
- mede o tempo de resposta em milissegundos

### nasa_api.py
Responsável por coletar dados ambientais da API da NASA.

### analysis.py
Realiza análise estatística dos tempos de reação coletados.

Estatísticas calculadas:

- média
- variância
- desvio padrão
- valor mínimo
- valor máximo
- filtragem de outliers

### database.py
Responsável pelo armazenamento dos dados utilizando SQLite.

---

## Estrutura de Dados Utilizadas

Este projeto utiliza diversas estruturas de dados importantes:

### Listas

Armazenamento das tentativas de reação.

Exemplo:
[(1, 280), (2, 310), (3, 265)]


### Dicionários

Manipulação dos dados retornados pela API da NASA em formato JSON.

### Banco de Dados Relacional

O sistema utiliza SQLite para armazenar sessões e tentativas.

Estrutura das tabelas:

**sessions**

- id
- data
- temperatura
- umidade
- radiação solar
- velocidade do vento
- pressão
- idade do usuário
- horas de sono

**trials**

- id
- session_id
- número da tentativa
- tempo de reação

---

## Dados Ambientais

Os dados ambientais são obtidos através da API:

NASA POWER API

Variáveis coletadas:

| Variável | Descrição |
|--------|--------|
| T2M | Temperatura do ar |
| RH2M | Umidade relativa |
| ALLSKY_SFC_SW_DWN | Radiação solar |
| WS2M | Velocidade do vento |
| PS | Pressão atmosférica |

Esses dados são coletados automaticamente com base na localização geográfica e data do experimento.

---

## Metodologia do Experimento

O experimento funciona da seguinte forma:

1. O usuário informa idade e horas de sono
2. O sistema executa múltiplas tentativas de tempo de reação
3. Cada tentativa registra o tempo em milissegundos
4. O sistema coleta dados ambientais da NASA
5. Todos os dados são armazenados no banco
6. Uma análise estatística é realizada sobre os resultados

Para evitar dados inválidos, o sistema remove **outliers**, considerando válidos apenas tempos entre:

100 ms e 600 ms.

---

## Possíveis Aplicações

Este tipo de sistema pode ser utilizado em áreas como:

- neurociência
- ciência cognitiva
- ergonomia
- segurança no trabalho
- esportes
- pesquisa sobre desempenho humano

---

## Trabalhos Futuros

Algumas melhorias planejadas para o projeto:

- coleta de dados com múltiplos participantes
- análise de correlação entre variáveis ambientais e tempo de reação
- visualização gráfica dos resultados
- aplicação de técnicas de machine learning
- expansão do sistema para coleta de dados em larga escala

---

## Tecnologias Utilizadas

- Python
- SQLite
- API meteorológica da NASA
- Estatística aplicada
- Estruturas de dados

---

## Autora

Luiza de Paula Matos  
Estudante de Ciência da Computação
