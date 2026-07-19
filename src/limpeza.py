import pandas as pd
from unidecode import unidecode

def converter_para_float(df, coluna):
    """
    Converte uma coluna com vírgula decimal para float.
    """

    if coluna in df.columns:
        df[coluna] = (
            df[coluna]
            .astype(str)
            .str.replace(',', '.', regex=False)
            .astype(float)
        )

    return df


def padronizar_colunas(df):

    """
    Padroniza os nomes das colunas.
    """

    novas_colunas = []
        
    for coluna in df.columns:

        coluna = unidecode(coluna)             # remove acentos
        coluna = coluna.lower()                # minusculas
        coluna = coluna.replace(' ', '_')      # espaço -> _

        novas_colunas.append(coluna)

    df.columns = novas_colunas

    return df

def converter_colunas_float(df, colunas):
    """
    Converte várias colunas para float.
    """

    for coluna in colunas:
        df = converter_para_float(df, coluna)

    return df

def carregar_dados():


    print('Entrou em carregar_dados')


    df_estoque = pd.read_csv(
        'dados/posicao-estoque-15-07-2026.csv',
        sep=';',
        encoding='latin1'
    )

    df_vendas = pd.read_csv(
        'dados/relatorioABCVenda.csv',
        sep=';',
        encoding='latin1'
    )

    print('Lendo arquivo de vendas com latin1')





    # Padroniza nomes
    df_estoque = padronizar_colunas(df_estoque)
    df_vendas = padronizar_colunas(df_vendas)

    # Converte colunas do estoque

    colunas_estoque = [
        'custo',
        'total'
    ]

    df_estoque = converter_colunas_float(
        df_estoque,
        colunas_estoque
    )


    colunas_vendas = [
    "faturamento",
    "preco_medio",
    "custo_total",
    "lucro",
    "margem",
    "markup",
    "participacao",
    "acumulado"
    ]


    df_vendas = converter_colunas_float(
    df_vendas,
    colunas_vendas
)

    return df_estoque, df_vendas