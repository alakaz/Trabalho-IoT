import pandas as pd
from sqlalchemy import create_engine

engine = create_engine('postgresql://postgres:123456@localhost:5432/iot_db')

df = pd.read_csv('../data/temperature_readings.csv')
df.columns = df.columns.str.lower()

df.to_sql('temperature_readings', engine, if_exists='replace', index=False)

print("Dados inseridos com sucesso!")
