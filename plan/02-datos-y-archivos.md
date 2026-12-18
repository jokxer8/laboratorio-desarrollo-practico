# Nivel 2 · Datos, archivos y programación orientada a objetos

[Volver al Plan Maestro](../PLAN-MAESTRO.md)

Implementación: persistencia, estructuras y responsabilidades.

## Lista de desarrollos

- [ ] **026** · **Gestor de tareas (To-Do List) con persistencia**. Guardar, editar y borrar tareas en un archivo JSON o CSV.
  - **Ruta:** C#. **Estado:** Pendiente.
  - **Comprobación:** Los cambios sobreviven al reinicio.

- [ ] **027** · **Agenda de contactos**. CRUD completo (Crear, Leer, Actualizar, Eliminar) con búsqueda por nombre.
  - **Ruta:** C#. **Estado:** Pendiente.
  - **Comprobación:** Una edición conserva el ID; la búsqueda ignora mayúsculas.

- [ ] **028** · **Gestor de gastos personales**. Registrar ingresos/egresos por categoría y generar resumen mensual.
  - **Ruta:** C#. **Estado:** Pendiente.
  - **Comprobación:** Los totales mensuales cuadran por categoría.

- [ ] **029** · **Sistema de inventario simple**. Control de stock, precios y alertas de bajo inventario.
  - **Ruta:** C# y SQL. **Estado:** Pendiente.
  - **Comprobación:** Un retiro sin stock no cambia inventario ni historial.

- [ ] **030** · **Conversor de CSV a JSON (y viceversa)**. Parseo y validación de estructuras de datos.
  - **Ruta:** C#. **Estado:** Pendiente.
  - **Comprobación:** Convierte comillas y comas sin perder filas.

- [ ] **031** · **Lector y analizador de logs**. Filtrar errores y contar frecuencia de eventos en un archivo `.log`.
  - **Ruta:** Bash / PowerShell. **Estado:** Pendiente.
  - **Comprobación:** Cuenta errores ficticios y avisa de líneas inválidas.

- [ ] **032** · **Juego de Tres en Raya (Tic-Tac-Toe)**. Para 2 jugadores o contra una IA básica (Minimax).
  - **Ruta:** Algoritmia → C++. **Estado:** Pendiente.
  - **Comprobación:** Detecta victoria, empate y jugada inválida.

- [ ] **033** · **Simulador de biblioteca**. Préstamo y devolución de libros con control de fechas y multas.
  - **Ruta:** C# y SQL. **Estado:** Pendiente.
  - **Comprobación:** Impide prestar dos veces el mismo ejemplar.

- [ ] **034** · **Generador de facturas en PDF**. Crear recibos estructurados a partir de datos ingresados.
  - **Ruta:** C# y LaTeX. **Estado:** Pendiente.
  - **Comprobación:** Las líneas y el total coinciden con el PDF.

- [ ] **035** · **Organizador de archivos**. Clasificar copias de prueba con vista previa y manejo de colisiones.
  - **Ruta:** Bash / PowerShell. **Estado:** Pendiente.
  - **Comprobación:** La vista previa muestra movimientos sin tocar Descargas.

- [ ] **036** · **Buscador de duplicados**. Comparar por SHA-256 sin eliminar automáticamente.
  - **Ruta:** Bash / PowerShell. **Estado:** Pendiente.
  - **Comprobación:** Detecta copias por hash sin borrar archivos.

- [ ] **037** · **Compresor y descompresor**. Empaquetar y extraer un ZIP propio en un directorio de pruebas.
  - **Ruta:** Bash / PowerShell. **Estado:** Pendiente.
  - **Comprobación:** Restaura el ZIP en una carpeta temporal.

- [ ] **038** · **Quiz / Trivia interactiva**. Cargar preguntas desde un archivo externo y calcular puntuación.
  - **Ruta:** C#. **Estado:** Pendiente.
  - **Comprobación:** El puntaje coincide con una ronda conocida.

- [ ] **039** · **Simulador de votación**. Registrar votos ficticios; no es un sistema electoral real.
  - **Ruta:** C# y SQL. **Estado:** Pendiente.
  - **Comprobación:** Un votante ficticio registra un solo voto.

- [ ] **040** · **Simulador de carrito de compras**. Aplicar cupones de descuento, impuestos y calcular envío.
  - **Ruta:** C#. **Estado:** Pendiente.
  - **Comprobación:** El cupón se aplica una vez y el total cuadra.

- [ ] **041** · **Bóveda local de laboratorio**. Cifrar datos ficticios con una biblioteca mantenida; no almacenar credenciales reales.
  - **Ruta:** C#. **Estado:** Pendiente.
  - **Comprobación:** La clave incorrecta no devuelve datos de prueba.

- [ ] **042** · **Diario local cifrado**. Practicar cifrado autenticado con una biblioteca mantenida y notas ficticias.
  - **Ruta:** C#. **Estado:** Pendiente.
  - **Comprobación:** Una nota se recupera y la alteración del archivo se detecta.

- [ ] **043** · **Generador de códigos QR**. Crear imágenes QR a partir de enlaces o texto.
  - **Ruta:** C#. **Estado:** Pendiente.
  - **Comprobación:** Un lector recupera el texto original del QR.

- [ ] **044** · **Redimensionador masivo de imágenes**. Cambiar resolución o formato de múltiples fotos a la vez.
  - **Ruta:** C#. **Estado:** Pendiente.
  - **Comprobación:** La copia mantiene proporción; el original queda intacto.

- [ ] **045** · **Simulador de estacionamiento**. Control de espacios disponibles, horas de entrada y cobro por tarifa.
  - **Ruta:** C#. **Estado:** Pendiente.
  - **Comprobación:** No excede capacidad y cobra la tarifa documentada.

- [ ] **046** · **Implementación de Pila (Stack) y Cola (Queue)**. Crear las estructuras desde cero con nodos.
  - **Ruta:** Algoritmia → C. **Estado:** Pendiente.
  - **Comprobación:** La pila devuelve el último y la cola el primero.

- [ ] **047** · **Implementación de Lista Enlazada**. Simple y doblemente enlazada.
  - **Ruta:** Algoritmia → C. **Estado:** Pendiente.
  - **Comprobación:** Inserta y retira en cabeza, medio y cola.

- [ ] **048** · **Árbol Binario de Búsqueda (BST)**. Inserción, búsqueda y recorridos (in-order, pre-order, post-order).
  - **Ruta:** Algoritmia → C. **Estado:** Pendiente.
  - **Comprobación:** El recorrido en orden devuelve datos ordenados.

- [ ] **049** · **Validador de paréntesis balanceados**. Verificar expresiones matemáticas o código usando pilas.
  - **Ruta:** Algoritmia → C. **Estado:** Pendiente.
  - **Comprobación:** Acepta ([{}]) y rechaza ([)].

- [ ] **050** · **Simulador de Blackjack**. Practicar reglas, sin apuestas ni dinero real.
  - **Ruta:** Algoritmia → C++. **Estado:** Pendiente.
  - **Comprobación:** El valor del as cambia de 11 a 1 cuando hace falta.
