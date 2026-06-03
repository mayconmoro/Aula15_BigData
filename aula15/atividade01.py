# Atividade 01:
# A equipe de análise de dados precisa consultar algumas informações armazenadas no banco de dados MySQL da tabela materiais_construcao.csv.

# Bibliotecas a serem utilizadas
from sqlalchemy import create_engine
import pandas as pd 

# Atividade 1.1 - Realizar a conexão com o banco de dados; 
# Variáveis de conexão
host = 'localhost' # ou 127.0.0.1
user = 'root'
password = ''
database = 'bd_mod02_aula03'

# Variável URL de conexão -> ordem dos argumentos tem que ser exatamento igual abaixo descrita.
engine = create_engine(
    f'mysql+pymysql://{user}:{password}@{host}/{database}'
)

# Atividade 1.2 - Mostrar todos os registros da tabela materiais_construcao; 
consulta01 = '''
    SELECT 
	    * 
    FROM 
	materiais_construcao;
'''

# ATividade 1.3 - Mostrar apenas as colunas produto e preco; 
consulta02 = '''
    SELECT
        produto,
        preco
    FROM
        materiais_construcao;
'''

# Atividade 1.4 - Mostrar apenas os produtos da categoria cimento; 
consulta03 = '''
    SELECT
        *
    FROM
        materiais_construcao
    WHERE categoria = 'cimento';
'''

# Atividade 1.5 - Mostrar os produtos com preço acima de 200;
consulta04 = '''
    SELECT 
        * 
    FROM 
        materiais_construcao
    WHERE preco > 200;
'''

# Atividade 1.6 - Mostrar os produtos da categoria agregado com preço acima de 200; 
consulta05 = '''
    SELECT 
        * 
    FROM 
        materiais_construcao
    WHERE categoria = 'agregado'
    AND preco > 200
    ORDER BY preco ASC;
'''

# Atividade 1.7 - Mostrar os produtos com quantidade vendida acima de 3000 e da categoria cimento; 
consulta06 = '''
    SELECT 
        * 
    FROM 
        materiais_construcao
    WHERE categoria = 'cimento'
    AND `quantidade_vendida` > 3000
    ORDER BY `quantidade_vendida`ASC;
'''

# Atividade 1.8 - Mostrar os produtos do fornecedor local ou votoran; 
consulta07 = '''
    SELECT 
        * 
    FROM 
        materiais_construcao
    WHERE fornecedor = 'nacional'
    OR fornecedor = 'votoran'
    ORDER BY fornecedor ASC;
'''

# Atividade 1.9 - Mostrar os produtos da categoria alvenaria do fornecedor olaria; 
consulta08 = '''
    SELECT
        *
    FROM
        materiais_construcao
    WHERE categoria = 'alvenaria' AND fornecedor = 'olaria'
    ORDER BY fornecedor ASC;
'''

# Atividade 2.0 - Armazenar o resultado de cada consulta em um DataFrame;

df_consulta01 = pd.read_sql(consulta01, engine)
df_consulta02 = pd.read_sql(consulta02, engine)
df_consulta03 = pd.read_sql(consulta03, engine)
df_consulta04 = pd.read_sql(consulta04, engine)
df_consulta05 = pd.read_sql(consulta05, engine)
df_consulta06 = pd.read_sql(consulta06, engine)
df_consulta07 = pd.read_sql(consulta07, engine)
df_consulta08 = pd.read_sql(consulta08, engine)

print(df_consulta01.head())
print(df_consulta02.head())
print(df_consulta03.head())
print(df_consulta04.head())
print(df_consulta05.head())
print(df_consulta06.head())
print(df_consulta07.head())
print(df_consulta08.head())