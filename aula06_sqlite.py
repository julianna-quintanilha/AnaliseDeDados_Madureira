import sqlite3
import pandas as pd 

# Conectar ao banco de dados (ou cria automaticamente, se não existir):
conexao = sqlite3.connect('vendas_online.db')

# Abre e lê o arquivo CSV
df = pd.read_csv('vendas_produtos.csv')

# Pega o arquivo CSV e armazena na tabela 'produtos' no bd
df.to_sql('produtos', conexao, if_exists='replace', index=False)