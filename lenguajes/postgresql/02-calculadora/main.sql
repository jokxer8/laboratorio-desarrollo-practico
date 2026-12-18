-- Cambia a o b para probar otros valores. No se crean tablas.
WITH entrada AS (
    SELECT CAST(10.0 AS DECIMAL(12,4)) AS a,
           CAST(4.0 AS DECIMAL(12,4)) AS b
)
SELECT a + b AS suma,
       a - b AS resta,
       a * b AS multiplicacion,
       (a * 1.0) / NULLIF(b, 0) AS division
FROM entrada;
