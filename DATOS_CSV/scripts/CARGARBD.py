########################### SCRIPT PARA CARGAR LA BASE DE DATOS ################

import pandas as pd
from sqlalchemy import create_engine

# Leer CSV limpio
df = pd.read_csv(r'../nuevosdatos.csv')

# Conexion SQL Server
server = r'.\SQLEXPRESS'
database = 'VentasDB'

connection_string = (
    f"mssql+pyodbc://@{server}/{database}"
    "?driver=ODBC+Driver+17+for+SQL+Server"
    "&trusted_connection=yes"
)

engine = create_engine(connection_string)

print("Conexion exitosa")

#################################################################
######################## TABLA CUSTOMERS ########################
#################################################################

df = df[df['customer_name'].str.lower() != 'nan']

customers_df = df[
    ['customer_id', 'customer_name']
].drop_duplicates()

customers_df.to_sql(
    'customers',
    engine,
    if_exists='append',
    index=False
)

print("Clientes cargados")

#################################################################
######################## TABLA INVOICES #########################
#################################################################

invoices_df = df[
    [
        'invoice_id',
        'issue_date',
        'customer_id',
        'item_description',
        'qty',
        'unit_price',
        'total',
        'status'
    ]
]

invoices_df.to_sql(
    'invoices',
    engine,
    if_exists='append',
    index=False
)

print("Facturas cargadas")
print("Carga completa finalizada")
