# 01 · Hola, mundo en SQL · PostgreSQL

[Volver al lenguaje](../README.md) · [Siguiente: calculadora](../02-calculadora/README.md)

**Necesitas:** Instancia de prueba y cliente psql.

| Pregunta | En palabras simples |
|---|---|
| ¿Por qué? | Un primer resultado confirma que empezaste por el camino correcto. |
| ¿Para qué? | Mostrar un saludo y reconocer dónde aparece la salida. |
| ¿Cómo? | Abre [el código](main.sql) y sigue los pasos de abajo. |
| ¿Cuándo usarlo? | Al empezar con una herramienta o comprobar que el entorno está listo. |

## Haz la práctica

Desde esta carpeta:

```bash
psql -X -v ON_ERROR_STOP=1 -d TU_BASE_DE_PRUEBA -f main.sql
```

También puedes copiar el SQL en una pestaña de consultas del motor correspondiente. Los comandos con `<` están escritos para Bash. En SQL Server, `-E` usa autenticación integrada cuando está configurada.

**Resultado esperado:** `Hola, mundo!`.

Cambia «mundo» por tu nombre. Repite la ejecución y comprueba que cambió la salida.

[Estado de comprobación y casos de prueba](../../../VERIFICACION.md)
