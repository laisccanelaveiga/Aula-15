from sqlalchemy import create_engine
import pandas as pd 

host = "localhost"
user = "root"
password = ""
database = "bd_mod02_aula03"

engine = create_engine(
    f'mysql+pymysql://{user}:{password}@{host}/{database}'
)

query = '''
    SELECT * FROM materiais_construcao;
'''

query2 = '''
    SELECT produto, preco FROM materiais_construcao;
'''

query3 = '''
    SELECT * FROM materiais_construcao
    WHERE categoria = 'cimento';
'''

query4 = '''
    SELECT * FROM materiais_construcao
    WHERE preco > 200;
'''

query5 = '''
    SELECT * FROM materiais_construcao
    WHERE categoria = 'agregado'
    AND preco > 200;
'''

query6 = '''
    SELECT * FROM materiais_construcao
    WHERE categoria = 'cimento'
    AND quantidade_vendida > 3000;
'''

query7 = '''
    SELECT * FROM materiais_construcao
    WHERE fornecedor = 'votoran'
    OR fornecedor = 'local';
'''

query8 = '''
    SELECT * FROM materiais_construcao
    WHERE fornecedor = 'olaria'
    AND categoria = 'alvenaria';
'''

df_todos_os_registros = pd.read_sql(query, engine)
df_produtos_prod_preco = pd.read_sql(query2, engine)
df_produtos_cimento = pd.read_sql(query3, engine)
df_produtos_acima_200 = pd.read_sql(query4, engine)
df_produtos_agregado_200 = pd.read_sql(query5, engine)
df_produtos_3000_cimento = pd.read_sql(query6, engine)
df_produtos_votoran_local = pd.read_sql(query7, engine)
df_produtos_olaria_alvenaria = pd.read_sql(query8, engine)


print(df_todos_os_registros)
print(df_produtos_prod_preco)
print(df_produtos_cimento)
print(df_produtos_acima_200)
print(df_produtos_agregado_200)
print(df_produtos_3000_cimento)
print(df_produtos_votoran_local)
print(df_produtos_olaria_alvenaria)
