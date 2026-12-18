# 01 · Hola, mundo en LaTeX

[Volver al lenguaje](../README.md) · [Siguiente: calculadora](../02-calculadora/README.md)

**Necesitas:** Distribución moderna de LaTeX con la clase article.

| Pregunta | En palabras simples |
|---|---|
| ¿Por qué? | Un primer resultado confirma que empezaste por el camino correcto. |
| ¿Para qué? | Mostrar un saludo y reconocer dónde aparece la salida. |
| ¿Cómo? | Abre [el código](main.tex) y sigue los pasos de abajo. |
| ¿Cuándo usarlo? | Al empezar con una herramienta o comprobar que el entorno está listo. |

## Haz la práctica

Desde esta carpeta:

```bash
pdflatex -no-shell-escape -halt-on-error main.tex
```

**Resultado esperado:** `Hola, mundo!`.

Cambia «mundo» por tu nombre. Repite la ejecución y comprueba que cambió la salida.

[Estado de comprobación y casos de prueba](../../../VERIFICACION.md)
