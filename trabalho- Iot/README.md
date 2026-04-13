# Pipeline de Dados IoT

## Tecnologias
- Python
- Docker
- PostgreSQL
- Streamlit

## Como executar

docker run --name postgres-iot -e POSTGRES_PASSWORD=123456 -p 5432:5432 -d postgres

pip install pandas psycopg2-binary sqlalchemy streamlit plotly

python src/pipeline.py
streamlit run src/dashboard.py
