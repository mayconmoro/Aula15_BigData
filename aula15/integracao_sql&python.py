# Bibliotecas para integrar MySQL com Python no VSCode
# pymysql e sqlalchemy

# A integração necessita da senha e do usuário = no manager 
from sqlalchemy import create_engine

#Importar o Pandas
import pandas as pd 

# Variáveis de conexão
host = 'localhost' # ou 127.0.0.1
user = 'root'
password = ''
database = 'bd_mod02_aula03'

# Variável URL de conexão -> ordem dos argumentos tem que ser exatamento igual abaixo descrita.
engine = create_engine(
    f'mysql+pymysql://{user}:{password}@{host}/{database}'
)

# Variável query
query1 = '''
    SELECT 
        produto, `Custo Unitario` 
    FROM
        cadastro_produtos
    WHERE `Custo Unitario` > 200
    ORDER BY `Custo Unitario` ASC;
'''

query2 = '''
    SELECT
        *
    FROM
        cadastro_produtos
    WHERE marca = 'hashtag'
    AND `Preço Unitario` < 25;
'''

# Recebendo os dados da tabela 
df_produtos = pd.read_sql(query2, engine)

#print(engine)
print(df_produtos)

