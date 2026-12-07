import sqlite3
import pandas as pd 

# 1. Conecta (ou cria) o banco local vendas_online.db
conexao = sqlite3.connect('vendas_online.db')

# 2. Lê os csv e salva como tabela do SQLite 
pd.read_csv('vendas_clientes.csv').to_sql('clientes', conexao, if_exists='replace', index=False)
pd.read_csv('vendas_pedidos.csv').to_sql('pedidos', conexao, if_exists='replace', index=False)
pd.read_csv('vendas_produtos.csv').to_sql('produtos', conexao, if_exists='replace', index=False)

print('Banco atualizado com clientes, pedidos e produtos!')

query = '''
    SELECT c.nome, p.data_pedido, p.valor_total
    FROM clientes c
    JOIN pedidos p ON c.id_cliente = p.id_cliente
'''

df_resultado = pd.read_sql_query(query, conexao)
print(df_resultado.head())
# Saída esperada 0: Ana Silva | 2024-01-10 | 1250.00 
