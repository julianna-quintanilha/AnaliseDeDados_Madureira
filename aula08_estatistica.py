import sqlite3, pandas as pd, numpy as np, matplotlib.pyplot as plt

#Conectar o banco de dados 
conexao = sqlite3.connect('vendas_online.db')
df_produtos = pd.read_sql_query('SELECT * FROM produtos', conexao)

# 2.Converter a coluna 'preço' para Array Numpy
precos_array = df_produtos['preco'].to_numpy()
print(type(precos_array),'-> Total',len(precos_array))

# Cálculo da Média e Mediana
media = np.mean(precos_array)
mediana = np.median(precos_array)
distancia = (media - mediana)/mediana

print(f"Média: R${media:.2f}")
print(f"Mediana: R${mediana:.2f}")
print(f"Distância: R${distancia * 100:.2f}%")

#Como interpretar essa distância 
if abs(distancia) <= 0.10:                #10%
    print("A média é confiável!")   
elif abs(distancia) < 0.25:               #25%
    print("Influência moderada de valores externos")
else:
    print("Média não confiável! Use a mediana como referência.")

plt.hist(precos_array, bins = 20, color ='#008080',edgecolor = 'white')

#Teste mudar o valor de bins para 10 ou 30 para ver a diferença
plt.title ('Distribuição dos Preços e Produtos')
plt.xlabel("Preço(R$)")
plt.ylabel("Quantidade dos Produtos")
plt.show ()