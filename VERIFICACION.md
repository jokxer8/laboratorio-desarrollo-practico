# Qué comprobamos y cómo repetirlo

[Volver al catálogo](README.md)

| Ruta | Estado | Evidencia |
|---|---|---|
| C, C++ y Bash | Ejecutadas en Linux | 8/8 casos por lenguaje: saludo; cálculo normal, cero, signos, límite, texto no numérico, fuera de rango y argumento faltante. |
| SQL · SQLite | Ejecutada en memoria | 3/3: saludo, cuatro operaciones y división entre cero con resultado NULL. |
| Algoritmia | Recorrido manual | Con 10 y 4 se obtienen 14, 6, 40 y 2.5. Con 10 y 0 se obtienen 10, 10 y 0; se toma la rama «División: no definida». No se usó un intérprete. |
| C#, PowerShell, MySQL, PostgreSQL, SQL Server y LaTeX | Ejecución pendiente | El entorno de comprobación no tenía sus herramientas de ejecución o una instalación completa. Verifica con los pasos de cada práctica. SQLite no valida otros motores. |

## Repite las pruebas ejecutadas

En Linux, con Python 3, GCC, G++, Bash y awk, ejecuta desde la raíz:

```bash
python3 pruebas/verificar.py
```

El [verificador](pruebas/verificar.py) compila con advertencias tratadas como errores, ejecuta los programas publicados y contrasta cada salida. La base de SQLite vive en memoria; no se crea un archivo de datos. Los ejecutables de prueba se eliminan al finalizar. No se requiere conexión de red.

Conserva el comando, la versión de las herramientas y la salida si haces una validación en otro entorno.
