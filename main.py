import pandas as pd
from src.limpeza import converter_para_float
from src.limpeza import carregar_dados

pd.set_option("display.max_columns", None)
pd.set_option("display.width", 200)
pd.set_option("display.max_colwidth", None)


df = pd.read_csv(
    "dados/posicao-estoque-15-07-2026.csv",
    sep=";",
    encoding="latin1"
)

df_vendas = pd.read_csv(
    "dados/relatorioABCVenda.csv",
    sep=";",
    encoding="latin1"
)

df = converter_para_float(df, 'Custo')
df = converter_para_float(df, 'Total')




#print(df["Custo"].head())
#print(df["Total"].head())
#df["Custo"] = df["Custo"].astype(float)
#df["Total"] = df['Total'].astype(float)
#print(type(df["Custo"][0]))
#print(type(df["Total"][0]))
#df.info()
#print(df.columns)

#print(df.head(10))

"""
total = df['Total'].sum()
print(f"Valor total do estoque: R$ {total:,.2f}")

lojas = df['Loja'].nunique()
print(f'Sao {lojas} lojas no total.')


# Agrupar
estoque_por_loja = df.groupby('Loja')['Total'].sum()
print(estoque_por_loja)

# Descobrir maior loja
maior_loja = estoque_por_loja.idxmax()

# Descobrir maior valor
maior_valor = estoque_por_loja.max()

print(f'Loja com maior estoque: {maior_loja}')
print(f'Valor do estoque: R${maior_valor:,.2f}')

print(df_vendas.head())

df_vendas.info()

"""


print(df.dtypes)
print("=" * 60)
print(df_vendas.dtypes)

print(df['Codigo'].head())
print(df_vendas['Código'].head())


from src.limpeza import (
    converter_para_float,
    padronizar_colunas
)

df = padronizar_colunas(df)
df_vendas = padronizar_colunas(df_vendas)

print(df.columns)

print('='*100)

print(df_vendas.columns)


df_estoque, df_vendas = carregar_dados()

print(df_estoque.head())

print('='*100)

print(df_vendas.head())


print(df_vendas.head())
