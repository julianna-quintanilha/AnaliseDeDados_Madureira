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


# Clientes vem do Banco SQLite, pedidos vem do relatório CSV
df_clientes = pd.read_sql_query('SELECT * FROM clientes', conexao)
df_pedidos = pd.read_csv('vendas_pedidos.csv')

# Unindo os dois em um DataFrame pela acoluna 'id_cliente'
df_unido = pd.merge(df_clientes, df_pedidos, on='id_cliente', how='inner')
print("\nRelatorio com merge:")
print(df_unido[['nome', 'data_pedido', 'valor_total']].head())


# Bônus: Juntando 3 tabelas com SQL
import sqlite3
import pandas as pd

# Conctando a consulta SQL 
conexao = sqlite3.connect('vendas_online.db')

# Criando consulta SQL 
consulta = '''
SELECT
c.nome AS cliente,
pr.nome AS produto,
p.valor_total

FROM pedidos p

JOIN clientes c 
ON p.id_cliente = c.id_cliente

JOIN produtos pr
ON p.id_produto = pr.id_produto

LIMIT 5;
'''

# Executando a consulta e armazenando o resultado 
df_resultado = pd.read_sql_query(consulta, conexao)

# Exibindo o resultado 
print("\nResultado da consulta:")
print(df_resultado)

# Fechando a conexão
conexao.close()
