# 02 · Calculadora básica en LaTeX

[Volver al lenguaje](../README.md) · [Anterior: Hola, mundo](../01-hola-mundo/README.md)

**Necesitas:** Distribución moderna de LaTeX con la clase article.

| Pregunta | En palabras simples |
|---|---|
| ¿Por qué? | Una calculadora obliga a distinguir un número válido de una operación sin resultado. |
| ¿Para qué? | Practicar suma, resta, multiplicación, división y un caso límite. |
| ¿Cómo? | Abre [el código](main.tex) y sigue los pasos de abajo. |
| ¿Cuándo usarlo? | Cuando ya sabes mostrar una salida y quieres tomar una decisión a partir de los datos. |

## Haz la práctica

Desde esta carpeta:

```bash
pdflatex -no-shell-escape -halt-on-error main.tex
```

**Resultado esperado:** Con 10 y 4: suma **14**, resta **6**, multiplicación **40**, división **2.5**.

Cambia los números de la instrucción `\Calculadora{10}{4}` y vuelve a compilar. El archivo ya trae un segundo caso con divisor cero. Verás los resultados en el PDF, no en la consola.

[Estado de comprobación y casos de prueba](../../../VERIFICACION.md)
