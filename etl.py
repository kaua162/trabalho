import pandas as pd
import glob

arquivos = glob.glob("dados/*.csv")

dfs = []
for arquivo in arquivos:
    df = pd.read_csv(arquivo, sep=';', encoding='utf-8')
    dfs.append(df)

dados = pd.concat(dfs, ignore_index=True)
# Converter data
dados['Data de Compra'] = pd.to_datetime(
    dados['Data de Compra'], format='%d/%m/%Y'
)

# Criar colunas de tempo
dados['ano'] = dados['Data de Compra'].dt.year
dados['mes'] = dados['Data de Compra'].dt.month
dados['dia_semana'] = dados['Data de Compra'].dt.day_name()

# Corrigir categoria
dados['Categoria'] = dados['Categoria'].replace('-', 'Não categorizado')

# Converter valor
dados['Valor (em R$)'] = pd.to_numeric(
    dados['Valor (em R$)'], errors='coerce'
)
def tratar_parcela(p):
    if p == 'Única':
        return 1, 1
    elif '/' in str(p):
        n, t = p.split('/')
        return int(n), int(t)
    return None, None

dados[['num_parcela','total_parcelas']] = dados['Parcela'].apply(
    lambda x: pd.Series(tratar_parcela(x))
)
from sqlalchemy import create_engine

engine = create_engine('sqlite:///dw.db')

dados.to_sql('FATO_TRANSACAO', engine, if_exists='replace', index=False)
from sqlalchemy import create_engine

engine = create_engine('postgresql://postgres:SUA_SENHA@localhost:5432/dw_cartoes')

dados.to_sql('fato_transacao', engine, if_exists='append', index=False)
