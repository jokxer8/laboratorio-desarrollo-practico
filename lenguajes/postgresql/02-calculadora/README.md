# 02 · Calculadora básica en SQL · PostgreSQL

[Volver al lenguaje](../README.md) · [Anterior: Hola, mundo](../01-hola-mundo/README.md)

**Necesitas:** Instancia de prueba y cliente psql.

| Pregunta | En palabras simples |
|---|---|
| ¿Por qué? | Una calculadora obliga a distinguir un número válido de una operación sin resultado. |
| ¿Para qué? | Practicar suma, resta, multiplicación, división y un caso límite. |
| ¿Cómo? | Abre [el código](main.sql) y sigue los pasos de abajo. |
| ¿Cuándo usarlo? | Cuando ya sabes mostrar una salida y quieres tomar una decisión a partir de los datos. |

## Haz la práctica

Desde esta carpeta:

```bash
psql -X -v ON_ERROR_STOP=1 -d TU_BASE_DE_PRUEBA -f main.sql
```

También puedes copiar el SQL en una pestaña de consultas del motor correspondiente. Los comandos con `<` están escritos para Bash. En SQL Server, `-E` usa autenticación integrada cuando está configurada.

**Resultado esperado:** Con 10 y 4: suma **14**, resta **6**, multiplicación **40**, división **2.5**.

Cambia el segundo número (`b`) de 4 a 0. La división devuelve `NULL`, que aquí indica que no tiene resultado; las otras operaciones siguen siendo válidas. La consulta no crea tablas ni guarda registros.

[Estado de comprobación y casos de prueba](../../../VERIFICACION.md)
