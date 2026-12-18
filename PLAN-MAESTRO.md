# Plan Maestro · 100 desarrollos

[Volver al laboratorio](README.md) · [Ver pruebas y resultados](VERIFICACION.md) · [Proponer una mejora](CONTRIBUTING.md)

Conservamos la numeración de la lista original, del **001 al 100**. **Hola, mundo** es el ejercicio de arranque **000** y queda fuera del conteo. **001 · Calculadora** está publicado en 11 rutas: es un desarrollo con varias implementaciones, no 11 desarrollos distintos.

| Nivel | Desarrollos | Publicados | Completos |
|---|---:|---:|---:|
| [Fundamentos y lógica](plan/01-fundamentos.md) | 001–025 | 2 de 25 | 1 de 25 |
| [Datos, archivos y programación orientada a objetos](plan/02-datos-y-archivos.md) | 026–050 | 0 de 25 | 0 de 25 |
| [Web, API y bases de datos](plan/03-web-y-datos.md) | 051–075 | 0 de 25 | 0 de 25 |
| [Arquitectura y tiempo real](plan/04-arquitectura.md) | 076–100 | 0 de 25 | 0 de 25 |
| **Total** | **100** | **2 publicados, 98 por publicar** | **1 de 100** |

Cada nivel tiene **25 casillas**. Marcamos una cuando el código y las instrucciones estén publicados, las pruebas comprometidas hayan pasado y se pueda revisar la evidencia. **001** sigue sin marcar: 11 rutas publicadas, 6 ejecutadas, 1 revisada manualmente y 4 pendientes. **002** completa el alcance de temperatura con [22 comprobaciones aprobadas](https://github.com/jokxer8/laboratorio-desarrollo-practico/actions/runs/50339080939).

## Próximo bloque

1. **002 Conversor de unidades:** [primera entrega de temperatura](lenguajes/csharp/03-conversor-temperatura/README.md), comprueba conversiones de ida y vuelta. Longitud y peso son extensiones opcionales.
2. **003 Palíndromos:** normaliza el texto antes de compararlo.
3. **004 Generador de contraseñas:** usa la biblioteca del lenguaje, sin almacenar claves.
4. **005 Contador de texto:** define qué cuenta como palabra antes de medir.

La comprobación por motor de **001** sigue en paralelo. Más adelante reutilizaremos lo aprendido: **026 Tareas → 057 API → 061 Kanban**, **029 Inventario → 067 Tablero de indicadores** y **056 Autenticación → 076 Chat → 077 Pizarra → 078 Editor**. El gestor de gastos quedó como **028**, el conversor CSV/JSON como **030** y la mesa de ayuda como **068**.

## Dónde va el código y qué significa cada estado

- La organización física sigue siendo **por lenguaje** dentro de `lenguajes/`; los niveles son índices, no copias del código. La ruta recomendada se puede ampliar si otra implementación enseña algo distinto.
- Cada desarrollo debe explicar **por qué**, **para qué**, **cómo** y **cuándo usarlo**. Debe incluir instrucciones, ejemplos, un caso normal, un caso límite y evidencia reproducible.
- **Pendiente**: solo está en el plan. **En desarrollo**: hay trabajo sin publicar. **Publicado**: código e instrucciones están en `main`. **Validado**: se ejecutaron las pruebas pertinentes y se documentaron sus resultados. En una práctica con varias rutas, cada ruta conserva su propio estado.
- Aplicaciones con archivos, pagos, red, credenciales o notificaciones se prueban en local o en simulaciones autorizadas, con datos ficticios, sin gastos ni efectos sobre terceros.
- Incidencias, propuestas y revisiones se abren cuando haya trabajo concreto y una comprobación útil, no para llenar el calendario.
