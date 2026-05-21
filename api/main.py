######################################################################################################
############################################# MAIN API ################################################
######################################################################################################

from fastapi import FastAPI
from sqlalchemy import create_engine
import pandas as pd

######################################### CREACION DE LA API ##########################################

app = FastAPI()

######################################## DATOS SQL SERVER #############################################

server = r'.\SQLEXPRESS'
database = 'ventasDB'

######################################## CONEXION SQL SERVER ##########################################

connection_string = (
    f"mssql+pyodbc://@{server}/{database}"
    "?driver=ODBC+Driver+17+for+SQL+Server"
    "&trusted_connection=yes"
)
engine = create_engine(connection_string)

######################################## ENDPOINT PRINCIPAL ###########################################

@app.get("/")
def home():

    return {
        "message": "API Running Correctly"
    }

######################################## VENTAS POR MES ###############################################

@app.get("/sales/monthly")
def sales_monthly():

    try:

        # VISTA
        query = "SELECT * FROM vw_ventas_por_mes"

        # Conexion y lectura
        with engine.connect() as conn:

            df = pd.read_sql_query(
                query,
                conn
            )
        print("\nVENTAS POR MES")
        print(df)

        return df.to_dict(
            orient='records'
        )

    except Exception as e:

        return {
            "error": str(e)
        }

######################################## TOP CLIENTES #################################################

@app.get("/customers/top")
def top_customers():

    try:

        # VISTA
        query = "SELECT * FROM vw_top_clientes"

        # Conexion y lectura
        with engine.connect() as conn:

            df = pd.read_sql_query(
                query,
                conn
            )

        # Mostrar en terminal
        print("\nTOP CLIENTES")
        print(df)

        # Convertir a JSON
        return df.to_dict(
            orient='records'
        )

    except Exception as e:

        return {
            "error": str(e)
        }

######################################## EJECUCION LOCAL ##############################################

# Ejecutar con:
#
# uvicorn main:app --reload
#
# Swagger:
#
# http://127.0.0.1:8000/docs
#
######################################################################################################