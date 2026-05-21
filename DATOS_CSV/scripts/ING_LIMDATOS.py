import pandas as pd

# Leer CSV
df = pd.read_csv(r'../Datos.csv')

######################################################################################################
############################### 1. PERFILAMIENTO INICIAL DEL DATA SHEET ##############################
######################################################################################################
# Mostrar primeras filas
print("PRIMEROS REGISTROS")
print(df.head())

# Información general
print("\nINFO DEL DATASET")
print(df.info())

# Estadísticas
print("\nESTADISTISTICAS")
print(df.describe(include='all'))

# Valores nulos
print("\nVALORES NULOS")
print(df.isnull().sum())

# Duplicados
print("\nDUPLICADOS")
print(df.duplicated().sum())

######################################################################################################
########################################## 2. LIMPIEZA ###############################################
######################################################################################################

# 1. FECHAS
# Convertir fechas
df['issue_date'] = pd.to_datetime(
    df['issue_date'],
    errors='coerce'
)

# Mostrar fechas inválidas
print("\nFECHAS INVALIDAS")
print(df[df['issue_date'].isnull()])

# Formayo YYYY-MM-DD
df['issue_date'] = df['issue_date'].dt.strftime('%Y-%m-%d')

# 2. CAMPOS NUMERICOS 
# Limpiar unit_price
df['unit_price'] = (
    df['unit_price']
    .astype(str)
    .str.replace('$', '', regex=False)
    .str.replace('USD', '', regex=False)
    .str.replace(',', '', regex=False)
    .str.strip()
)

# Convertir a numero
df['unit_price'] = pd.to_numeric(
    df['unit_price'],
    errors='coerce'
)

######################################################################################################
######################################### 3.NORMALIZACIÓN DE CLIENTES ################################
######################################################################################################
# Normalizar nombres de clientes
df['customer_name'] = (
    df['customer_name']
    .astype(str)
    .str.strip()
    .str.title()
)
# Normalizar el estado del los clientes 
df['status'] = (
    df['status']
    .astype(str)
    .str.strip()
    .str.upper()
)

######################################################################################################
################################### 4. GESTION DE DUPLICADOS Y VALORES NULOS #########################
######################################################################################################

# Eliminar duplicados
df = df.drop_duplicates()
print(df.duplicated().sum())


# Valores Nulos 
print("\nNULOS DESPUES DE LIMPIEZA")
print(df.isnull().sum())
df['unit_price'] = df['unit_price'].fillna(0)
df = df.dropna(subset=['invoice_id'])
print("\n")
print(df.isnull().sum())
df = df.dropna(subset=['issue_date'])
df['total'] = df['total'].fillna(0)
print("\nDATOS LIMPIOS")
print(df.head())
print("\nINFORMACION FINAL")
print(df.info())

######################################################################################################
########################################### 5. CSV LIMPIO ############################################
######################################################################################################
df.to_csv(r'../nuevosdatos.csv', index=False)
print("\nCSV LIMPIO EXPORTADO")




