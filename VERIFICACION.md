# Qué comprobamos y cómo repetirlo

[Volver al catálogo](README.md)

| Ruta | Estado | Evidencia |
|---|---|---|
| C, C++ y Bash | Ejecutadas en Linux | 8/8 casos por lenguaje: saludo; cálculo normal, cero, signos, límite, texto no numérico, fuera de rango y argumento faltante. |
| SQL · SQLite | Ejecutada en memoria | 3/3: saludo, cuatro operaciones y división entre cero con resultado NULL. |
| Algoritmia | Recorrido manual | Con 10 y 4 se obtienen 14, 6, 40 y 2.5. Con 10 y 0 se obtienen 10, 10 y 0; se toma la rama «División: no definida». No se usó un intérprete. |
| C# y PowerShell | Ejecutadas en Ubuntu 24.04 | 8/8 casos por ruta: un saludo y siete casos de calculadora (normal, cero, signos, límite, entrada no numérica, fuera de rango y argumento faltante). |
| MySQL, PostgreSQL, SQL Server y LaTeX | Ejecución pendiente | El entorno de comprobación no tenía sus herramientas de ejecución o una instalación completa. Verifica con los pasos de cada práctica. SQLite no valida otros motores. |

## Repite las pruebas ejecutadas

En Linux, con Python 3, GCC, G++, Bash y awk, ejecuta desde la raíz:

```bash
python3 pruebas/verificar.py
```

El [verificador](pruebas/verificar.py) compila con advertencias tratadas como errores, ejecuta los programas publicados y contrasta cada salida. La base de SQLite vive en memoria; no se crea un archivo de datos. Los ejecutables de prueba se eliminan al finalizar. No se requiere conexión de red.

Conserva el comando, la versión de las herramientas y la salida si haces una validación en otro entorno.

## Automatización y conversor 002

[Pruebas del laboratorio en GitHub Actions](https://github.com/jokxer8/laboratorio-desarrollo-practico/actions/workflows/pruebas-laboratorio.yml) ejecuta trabajos independientes en Ubuntu estándar: repite el verificador anterior, valida los programas 000/001 de C# y PowerShell, y prueba el conversor 002. Los trabajos no acreditan los tres motores de bases de datos ni LaTeX. Para repetirlo:

```bash
python3 pruebas/verificar_conversor_temperatura.py
```

Las pruebas contrastan valores conocidos, el cero absoluto, entradas inválidas y una conversión de ida y vuelta con fracción. Cada ejecución enlaza al commit correspondiente. No se utilizan credenciales, despliegues ni equipos propios.

### Evidencia del piloto · 18 de diciembre de 2026

[Primera ejecución en el PR](https://github.com/jokxer8/laboratorio-desarrollo-practico/actions/runs/50339080939) en Ubuntu 24.04 estándar, con los archivos de programa, pruebas y flujo del commit `911511d`:

- **001 / Hola, mundo:** C 8/8, C++ 8/8, Bash 8/8 y SQLite 3/3, sin cambiar las rutas cubiertas.
- **002 (C# con destino .NET 8, SDK seleccionado 11.0.100 en este corte histórico):** compilación sin advertencias ni errores y **22/22** comprobaciones por consola. Incluye valores de referencia, temperaturas inválidas y una ida y vuelta. La prueba no equivale a validar la calculadora C# de 001.

### C# y PowerShell · 18 de diciembre de 2026

[Ejecución del PR #7](https://github.com/jokxer8/laboratorio-desarrollo-practico/actions/runs/50371746763), Ubuntu 24.04 estándar, código y pruebas del commit `4fe01db`. **C# 8/8** con SDK **8.0.428** seleccionado para ese trabajo y **PowerShell 8/8** con **7.6.10**. El conversor 002 también obtuvo **22/22** con el SDK 8 seleccionado. El conjunto anterior conserva **27/27** casos. Los 8 casos de cada nueva ruta incluyen el saludo y siete pruebas de calculadora; no representan ocho pruebas exclusivas de 001.

```bash
python3 pruebas/verificar_rutas_001.py csharp
python3 pruebas/verificar_rutas_001.py powershell
```

Selecciona el SDK .NET 8 o PowerShell 7 en el entorno de prueba según la ruta. Los cuatro entornos aún pendientes están en el [issue #3](https://github.com/jokxer8/laboratorio-desarrollo-practico/issues/3).
