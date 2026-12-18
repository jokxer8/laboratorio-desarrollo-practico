# 02 · Calculadora básica en C++

[Volver al lenguaje](../README.md) · [Anterior: Hola, mundo](../01-hola-mundo/README.md)

**Necesitas:** Compilador C++17, por ejemplo G++.

| Pregunta | En palabras simples |
|---|---|
| ¿Por qué? | Una calculadora obliga a distinguir un número válido de una operación sin resultado. |
| ¿Para qué? | Practicar suma, resta, multiplicación, división y un caso límite. |
| ¿Cómo? | Abre [el código](main.cpp) y sigue los pasos de abajo. |
| ¿Cuándo usarlo? | Cuando ya sabes mostrar una salida y quieres tomar una decisión a partir de los datos. |

## Haz la práctica

Desde esta carpeta:

```bash
g++ -std=c++17 -Wall -Wextra main.cpp -o practica
./practica 10 4
```

**Resultado esperado:** Con 10 y 4: suma **14**, resta **6**, multiplicación **40**, división **2.5**.

Prueba también `10 0`: las primeras tres operaciones siguen dando un resultado y la división aparece como «no definida». Si escribes `abc 4`, la entrada se rechaza con código de salida 2. Los operandos son enteros entre −1 000 000 y 1 000 000; el cociente puede tener decimales.

[Estado de comprobación y casos de prueba](../../../VERIFICACION.md)
