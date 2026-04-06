#  Data Platform Project

Pipeline de dados completo com ETL, armazenamento em banco relacional e exposição via API REST para consumo de dados analíticos.

---

##  Objetivo

Este projeto foi desenvolvido com o objetivo de simular um ambiente real de engenharia de dados, contemplando desde a ingestão de dados até a disponibilização de métricas via API.

A solução permite coletar dados externos, tratá-los, armazená-los em banco de dados e disponibilizar insights de forma estruturada para consumo.

---

##  Arquitetura

[API Externa] → [ETL - Python] → [PostgreSQL] → [API REST - FastAPI]

---

##  Tecnologias Utilizadas

- Python (Pandas, Requests)
- PostgreSQL
- FastAPI
- SQL
- Uvicorn
- Python-dotenv

---

##  Pipeline de Dados (ETL)

###  Extract
Coleta de dados via API pública.

###  Transform
- Limpeza de dados  
- Seleção de colunas relevantes  
- Padronização de estrutura  

###  Load
- Persistência em banco PostgreSQL  
- Criação de tabela  
- Inserção e atualização de dados  

---

##  API REST

A API foi desenvolvida utilizando FastAPI, permitindo acesso aos dados processados.

###  Endpoints

####  Listar usuários

####  Métricas por empresa


---

##  Exemplo de Retorno

```json
[
  {
    "company": "Romaguera-Crona",
    "total": 3
  }
]

git clone https://github.com/GuilhermedPaula023/Data-Pipeline-Project
cd data-platform-project

python -m venv venv
source venv/bin/activate  # Linux/macOS
venv\Scripts\activate     # Windows

pip install -r requirements.txt

python etl/pipeline.py

uvicorn api.main:app --reload

http://127.0.0.1:8000/docs

Possíveis Evoluções
Deploy em cloud (AWS/GCP)
Containerização com Docker
Orquestração com Airflow
Autenticação JWT
Integração com dashboards (Power BI / Looker)


Aprendizados
Construção de pipelines de dados ponta a ponta
Integração entre sistemas e APIs
Modelagem e persistência de dados
Criação de APIs escaláveis
Boas práticas de organização de projetos