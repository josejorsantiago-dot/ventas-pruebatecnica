# Proyecto End-to-End de Data Engineering

## Descripción

Este proyecto consiste en una solución End-to-End de Data Engineering para procesar, limpiar, modelar, exponer y visualizar datos de ventas obtenidos desde un archivo CSV con problemas de calidad de datos.

La solución fue desarrollada utilizando:
- Python para ETL y limpieza de datos
- SQL Server como base de datos
- FastAPI para la API REST
- Power BI para visualización
- GitHub para control de versiones

---

# Arquitectura del Proyecto

```text
CSV
 ↓
Python ETL
 ↓
SQL Server
 ↓
Views
 ↓
FastAPI
 ↓
Power BI
```

---

# Tecnologías Utilizadas

| Tecnología | Uso |
|---|---|
| Python | Limpieza y procesamiento |
| Pandas | Transformación de datos |
| SQL Server | Base de datos |
| FastAPI | API REST |
| SQLAlchemy | Conexión Python-SQL |
| PyODBC | Driver SQL Server |
| Power BI | Dashboard |
| GitHub | Repositorio |

---

# Estructura del Proyecto

```text
PRUEBA/
│
├── api/
│   └── main.py
│
│
├── DATOS_CSV/
│   ├── scripts/
│   │   ├── ING_LIMDATOS.py
│   │   └── CARGARBD.py
│   └── Datos.csv
│
├── BDSQLSERVER/
│   ├── Modelo_ER.png
│   └── VENTASDB.sql
│
│
├── dashboard/
│   └── dashboard.pbix
│
└── README.md
```

---

# 1. Ingesta y Limpieza de Datos

## Perfilamiento Inicial

Se realizó un análisis inicial del dataset para identificar:
- valores nulos
- fechas inválidas
- registros duplicados
- errores numéricos

Ejemplo:

```python
print(df.info())
print(df.isnull().sum())
print(df.duplicated().sum())
```

---

## Estandarización de Fechas

Las fechas fueron convertidas al formato:

```text
YYYY-MM-DD
```

Código:

```python
df['issue_date'] = pd.to_datetime(
    df['issue_date'],
    errors='coerce'
)
```

### Justificación

El parámetro `errors='coerce'` permite convertir fechas inválidas en valores nulos sin detener el proceso.

---

## Limpieza de Campos Numéricos

Las columnas numéricas fueron convertidas a formato numérico válido.

Ejemplo:

```python
df['total'] = pd.to_numeric(
    df['total'],
    errors='coerce'
)
```

### Justificación

Esto evita errores en cálculos y agregaciones.

---

## Normalización de Clientes

Los nombres de clientes fueron normalizados:
- mayúsculas
- eliminación de espacios

Código:

```python
df['customer_name'] = (
    df['customer_name']
    .str.upper()
    .str.strip()
)
```

### Justificación

Esto evita duplicidad causada por diferencias en escritura.

---

## Gestión de Valores Nulos

Se eliminaron registros incompletos utilizando:

```python
df = df.dropna()
```

---

## Gestión de Duplicados

Los registros duplicados fueron eliminados usando:

```python
df = df.drop_duplicates()
```

---

# 2. Modelado de Datos

## Base de Datos Utilizada

Se utilizó SQL Server debido a:
- integración con Power BI
- soporte para Stored Procedures
- facilidad de uso
- robustez para análisis relacional

---

# Esquema de Base de Datos

## Tabla customers

| Columna | Tipo |
|---|---|
| customer_id | VARCHAR(20) |
| customer_name | VARCHAR(100) |

### Justificación de Tipos de Datos
- `VARCHAR()`: permite almacenar nombres de clientes con longitud flexible, en este caso el customer_id, se eligio con este tipo de fato ya que hay clave que contiene caracteres del tipo string como C-100.

---

## Tabla invoices

| Columna | Tipo |
|---|---|
| invoice_id | VARCHAR(20)|
| issue_date | DATE |
| customer_id | INT |
| item_description  | VARCHAR (200) |
| qty | INT |
| unit_price | DECIMAL (12,2) |
| total | DECIMAL(12,2) |
| status | VARCHAR(50) |

### Justificación de Tipos de Datos

- `INT`: utilizado para identificadores y relaciones.
- `DATE`: adecuado para manejo de fechas.
- `DECIMAL(12,2)`: permite precisión financiera con 2 decimales.
- `VARCHAR(50)`: permite almacenar estados del tipo string, en este caso id, descrpcion, estado.

---

# Relación entre Tablas

```text
customers (1) → invoices (muchos)
```

Utilizando:

```text
customer_id
```

---

# Scripts SQL

El script se encuentran en:

```text
/BDSQLSERVER
```

Incluyendo:
- CREATE DATABASE
- CREATE TABLE
- PRIMARY KEYS
- FOREIGN KEYS
- Views

---

# Views

Vistas implementadas:
- `vw_ventas_por_mes`
- `vw_top_clientes`

### Justificación

El uso de vistas permite:
- centralizar lógica SQL y consultar los datos de manera eficiente
- simplificar la API

---

# 3. API REST

## Tecnología Utilizada

Se utilizó FastAPI debido a:
- facilidad de desarrollo
- alto rendimiento
- generación automática de Swagger/OpenAPI

---

# Endpoints

## Endpoint Principal

```http
/
```

Verifica funcionamiento de la API.

---

## Ventas Mensuales

```http
/sales/monthly
```

Ejecuta:

```sql
SELECT * FROM vw_ventas_por_mes
```

---

## Top 5 Clientes

```http
/customers/top
```

Ejecuta:

```sql
SELECT * FROM vw_top_clientes
```

---

# Swagger/OpenAPI

Documentación automática disponible en:

```text
http://127.0.0.1:8000/docs
```

---

# Ejecución de la API

```bash
uvicorn main:app --reload
```

---

# 4. Visualización

## Tecnología Utilizada

Se utilizó Power BI debido a:
- integración con SQL Server
- dashboards interactivos
- facilidad de análisis visual

---

# Visualizaciones Implementadas

## Tendencia Histórica de Ventas

Gráfica de líneas utilizando:

| Campo | Uso |
|---|---|
| issue_date | Eje X |
| total | Valores |

### Objetivo

Analizar comportamiento de ventas en el tiempo.

---

## Monto Pendiente y Deudores

Gráfica de barras utilizando:

| Campo | Uso |
|---|---|
| customer_name | Eje X |
| total | Valores |

Filtro aplicado:

```text
status = PENDING
```

### Objetivo

Identificar clientes deudores y montos pendientes de cobro.

---

## KPI de Monto Pendiente

Se creó una tarjeta KPI mostrando:
- monto total pendiente

Filtrado por:
```text
PENDING
```

---

# Cómo Ejecutar el Proyecto

## 1. Instalar Dependencias

```bash
pip install fastapi uvicorn sqlalchemy pyodbc pandas
```

---

## 2. Ejecutar Scripts ETL
La ejecución se realizo en Spyder, ejecutando los siguientes scripts.

Primero se ejecuta:
```bash
python ING_LIMDATOS.py
```
Y despues ejecutar:
```bash
python CARGARBD.py
```

---

## 3. Ejecutar API
Ingresar al Prompt y ejecutar la API, es necesario verificar la ruta para dirigirse al proyecto y apuntar a esa dirección en mi caso:  C:\Users\Dell\OneDrive\Escritorio\George\Prueba\api>
```bash
uvicorn main:app --reload
```

---

## 4. Abrir Swagger
Abri el navegador e ingresar la siguiente direccion:
```text
http://127.0.0.1:8000/docs
```
---

## 5. Abrir Dashboard

Abrir:

```text
dashboard.pbix
```

---

# Conclusión
Este proyecto demuestra un flujo completo End-to-End de Data Engineering incluyendo:
- ingesta
- limpieza
- modelado
- exposición mediante API
- visualización de datos

La solución fue desarrollada priorizando:
- simplicidad
- legibilidad
- estructura organizada
- mantenibilidad
- separación de responsabilidades