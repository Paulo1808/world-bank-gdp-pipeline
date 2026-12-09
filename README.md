# World Bank GDP Pipeline

Pipeline ETL em Python que coleta o PIB (US$ correntes) de países pela API do Banco Mundial, trata os dados com pandas e carrega em SQL Server.

## Fluxo
API do Banco Mundial → data/raw (JSON) → data/processed (CSV) → SQL Server (tabela gdp_data)

## Como executar
1. pip install -r requirements.txt
2. python src/extract_gdp.py
3. python src/transform_gdp.py
4. Crie a tabela (sql/create_table.sql) e rode python src/load_gdp_sql.py

## Detalhes
- Indicador: NY.GDP.MKTP.CD
- Países: BR, US, CN, IN, DE | Período: 1960–2024 (325 registros)
- Página 244 da API ignorada: [explique o motivo]

## Tecnologias
Python, pandas, requests, pyodbc, SQL Server
