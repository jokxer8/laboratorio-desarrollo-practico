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

## Automatización y conversor 002

[Pruebas del laboratorio en GitHub Actions](https://github.com/jokxer8/laboratorio-desarrollo-practico/actions/workflows/pruebas-laboratorio.yml) ejecuta dos trabajos independientes en Ubuntu estándar. El primero repite el verificador de arriba; **no** acredita las seis rutas pendientes de 001. El segundo compila y prueba la consola del conversor 002 con Python 3 y el SDK de .NET 8. Para repetirlo:

```bash
python3 pruebas/verificar_conversor_temperatura.py
```

Las pruebas contrastan valores conocidos, el cero absoluto, entradas inválidas y una conversión de ida y vuelta con fracción. Cada ejecución enlaza al commit correspondiente. No se utilizan credenciales, despliegues ni equipos propios.

### Evidencia del piloto · 18 de diciembre de 2026

[Primera ejecución en el PR](https://github.com/jokxer8/laboratorio-desarrollo-practico/actions/runs/50339080939) en Ubuntu 24.04 estándar, con los archivos de programa, pruebas y flujo del commit `911511d`:

- **001 / Hola, mundo:** C 8/8, C++ 8/8, Bash 8/8 y SQLite 3/3, sin cambiar las rutas cubiertas.
- **002 (C# con destino .NET 8):** compilación sin advertencias ni errores y **22/22** comprobaciones por consola. Incluye valores de referencia, temperaturas inválidas y una ida y vuelta. La prueba no equivale a validar la calculadora C# de 001.
