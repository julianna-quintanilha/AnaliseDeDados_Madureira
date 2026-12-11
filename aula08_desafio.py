import sqlite3, pandas as pd, numpy as np, matplotlib.pyplot as plt

# 1° Passo
conexao = sqlite3.connect('vendas_online.db')
df_pedidos = pd.read_sql_query('SELECT * FROM pedidos', conexao)
conexao.close()

# 2° Passo
ValorTotal_array = df_pedidos['valor_total'].to_numpy()
print(type(ValorTotal_array),'-> Total',len(ValorTotal_array))

# 3° Passo - Cálculo da Média e Mediana
media = np.mean(ValorTotal_array)
mediana = np.median(ValorTotal_array)
distancia = (media - mediana)/mediana

print(f"Média: R${media:.2f}")
print(f"Mediana: R${mediana:.2f}")
print(f"Distância: R${distancia * 100:.2f}%")

if abs(distancia) <= 0.10:                #10%
    print("A média é confiável!")   
elif abs(distancia) < 0.25:               #25%
    print("Influência moderada de valores externos")
else:
    print("Média não confiável! Use a mediana como referência.")


# 4° Passo - Histograma
plt.hist(ValorTotal_array, bins = 20, color ='#40cef5',edgecolor = 'white')

plt.title ('Distribuição dos Produtos dos Pedidos')
plt.xlabel("Preço (R$)")
plt.ylabel("Quantidade dos Produtos")
plt.show ()