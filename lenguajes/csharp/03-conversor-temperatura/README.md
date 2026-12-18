# 002 · Conversor de temperatura en C#

[Volver a prácticas de C#](../README.md) · [Plan Maestro](../../../PLAN-MAESTRO.md)

**Nivel:** básico · **Tipo:** aplicación de consola · **Alcance:** Celsius, Fahrenheit y Kelvin. Longitud y peso quedan como ampliaciones opcionales.

| Entrada | Conversión | Salida |
|---|---|---|
| `0 C F` | Celsius → Kelvin → Fahrenheit | `32 F` |
| `0 C K` | Celsius → Kelvin | `273.15 K` |
| `-274 C K` | Por debajo del cero absoluto | Mensaje de error; sin resultado |

- **¿Por qué?** Una temperatura puede representar la misma condición física con números distintos, según la escala.
- **¿Para qué?** Para convertir un valor entre tres escalas y detectar temperaturas imposibles.
- **¿Cómo?** Valida el valor y las dos unidades, utiliza Kelvin como referencia común y convierte a la escala de destino.
- **¿Cuándo usarlo?** Para practicar argumentos de consola, selección por unidades, validaciones y aritmética decimal. No es un instrumento de medición.

## Ejecútalo

Desde la raíz del repositorio, con el SDK de .NET 8:

```bash
dotnet run --project lenguajes/csharp/03-conversor-temperatura -- 0 C F
dotnet run --project lenguajes/csharp/03-conversor-temperatura -- 273.15 K C
```

Escribe las unidades en mayúscula o minúscula. Usa **punto decimal**, sin separadores de miles, para obtener la misma lectura con cualquier configuración regional. Un argumento incompleto, una unidad no admitida, un valor no finito o fuera de rango generan un mensaje y código de salida `2`.

## Comprueba lo aprendido

1. Convierte `70 F` a Celsius y usa el resultado para regresar a Fahrenheit. Debes recuperar aproximadamente `70 F`.
2. Prueba `-273.15 C K` y luego `-273.1501 C K`. El primer caso debe devolver `0 K`; el segundo debe rechazarse.
3. Comprueba el conjunto con `python3 pruebas/verificar_conversor_temperatura.py`. Las pruebas compilan y llaman a la misma aplicación que se ejecuta desde la terminal. La [pestaña Actions](https://github.com/jokxer8/laboratorio-desarrollo-practico/actions) registra la ejecución automática cuando está disponible.

**Pista:** convertir una temperatura a su misma unidad debe conservar el valor sin modificarlo.  
**Rectifica tu solución:** el cero absoluto equivale a `0 K`, `-273.15 C` y `-459.67 F`. Una temperatura inferior al mínimo se rechaza incluso si origen y destino son iguales.
