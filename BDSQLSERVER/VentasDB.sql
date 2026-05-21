CREATE DATABASE ventasDB;
GO
USE ventasDB;
GO

CREATE TABLE customers (
    customer_id VARCHAR(20) PRIMARY KEY,
    customer_name VARCHAR(150) NOT NULL
);

CREATE TABLE invoices (
    invoice_id VARCHAR(20) PRIMARY KEY,
    issue_date DATE NOT NULL,
	customer_id VARCHAR(20),
    item_description VARCHAR(200),
    qty INT,
    unit_price DECIMAL(12,2),
    total DECIMAL(12,2),
    status VARCHAR(50),
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
);

SELECT  * FROM customers;
SELECT  * FROM invoices;

--####################### VISTAS ######################
--1. VISTA VENTAS POR MES
CREATE VIEW vw_ventas_por_mes AS
SELECT
    FORMAT(issue_date, 'yyyy-MM') AS month,
    SUM(total) AS total_sales
FROM invoices
GROUP BY FORMAT(issue_date, 'yyyy-MM');
GO

-- CONSULTAR LA VISTA
SELECT * FROM vw_ventas_por_mes;
GO


--2. VISTA TOP 5 CLIENTES
CREATE VIEW vw_top_clientes AS
SELECT TOP 5
    c.customer_name,
    SUM(i.total) AS total_billing
FROM invoices i
JOIN customers c
    ON i.customer_id = c.customer_id
GROUP BY c.customer_name
ORDER BY total_billing DESC;
GO

-- CONSULTAR LA VISTA
SELECT * FROM vw_top_clientes;
GO

