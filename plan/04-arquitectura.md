# Nivel 4 · Arquitectura, tiempo real y sistemas avanzados

[Volver al Plan Maestro](../PLAN-MAESTRO.md)

Sistemas de laboratorio: concurrencia, fallos y mediciones.

## Lista de desarrollos

- [ ] **076** · **Chat en tiempo real**. Usar WebSockets con salas privadas, estado "escribiendo..." e historial.
  - **Ruta:** C#; JavaScript si aplica. **Estado:** Pendiente.
  - **Comprobación:** Dos clientes autorizados comparten historial sin cruzar salas.

- [ ] **077** · **Pizarra colaborativa en tiempo real**. Dibujo sincronizado entre múltiples usuarios en el navegador.
  - **Ruta:** C#; JavaScript si aplica. **Estado:** Pendiente.
  - **Comprobación:** Los trazos coinciden al reconectar dos clientes.

- [ ] **078** · **Editor de texto colaborativo**. Sincronización concurrente básica entre dos clientes.
  - **Ruta:** C#; JavaScript si aplica. **Estado:** Pendiente.
  - **Comprobación:** Dos ediciones convergen según una regla documentada.

- [ ] **079** · **Motor de búsqueda con índice invertido**. Indexar documentos y rankear resultados por relevancia.
  - **Ruta:** Algoritmia → C++. **Estado:** Pendiente.
  - **Comprobación:** Ordena resultados para un conjunto con relevancia conocida.

- [ ] **080** · **Caché en memoria (estilo Redis básico)**. Con soporte para expiración de claves (TTL) y política LRU.
  - **Ruta:** Algoritmia → C++. **Estado:** Pendiente.
  - **Comprobación:** Vencimiento y expulsión LRU superan casos separados.

- [ ] **081** · **Limitador de peticiones (Rate Limiter)**. Middleware para APIs usando algoritmos como *Token Bucket*.
  - **Ruta:** C#; JavaScript si aplica. **Estado:** Pendiente.
  - **Comprobación:** El límite se comprueba en una API local con reloj controlado.

- [ ] **082** · **Balanceador de carga simple**. Distribuir tráfico HTTP entre varios servidores backend (*Round Robin*).
  - **Ruta:** C#; JavaScript si aplica. **Estado:** Pendiente.
  - **Comprobación:** Reparte peticiones entre servicios locales.

- [ ] **083** · **Cola de tareas asíncronas (Job Queue)**. Procesamiento en segundo plano con reintentos ante fallos.
  - **Ruta:** C#; JavaScript si aplica. **Estado:** Pendiente.
  - **Comprobación:** Reintenta un fallo temporal sin duplicar efectos.

- [ ] **084** · **Sistema de archivos virtual en memoria**. Simular comandos tipo `mkdir`, `cd`, `ls`, `touch` y `rm`.
  - **Ruta:** Algoritmia → C. **Estado:** Pendiente.
  - **Comprobación:** Los comandos modifican solo el árbol en memoria.

- [ ] **085** · **Intérprete de un lenguaje propio**. Tokenizador (Lexer) y evaluador de expresiones matemáticas o lógica básica.
  - **Ruta:** Algoritmia → C. **Estado:** Pendiente.
  - **Comprobación:** Respeta precedencia y rechaza entradas inválidas.

- [ ] **086** · **Simulador de control de versiones (Mini-Git)**. Implementar `init`, `add`, `commit` y `log` usando hashes.
  - **Ruta:** Algoritmia → C. **Estado:** Pendiente.
  - **Comprobación:** Recupera el historial de dos versiones en una carpeta temporal.

- [ ] **087** · **Transferencia P2P local**. Intercambiar archivos propios entre pares locales y comprobar su integridad.
  - **Ruta:** C#; JavaScript si aplica. **Estado:** Pendiente.
  - **Comprobación:** Reconstruye un archivo propio y verifica su hash.

- [ ] **088** · **Motor de recomendaciones**. Sugerir películas o productos usando filtrado colaborativo básico.
  - **Ruta:** Algoritmia → C++. **Estado:** Pendiente.
  - **Comprobación:** Las recomendaciones son reproducibles y manejan la falta de historial.

- [ ] **089** · **Clasificador de spam**. Entrenar con datos sintéticos o autorizados; no acceder a buzones reales.
  - **Ruta:** C#; JavaScript si aplica. **Estado:** Pendiente.
  - **Comprobación:** Mide falsos positivos y negativos con un conjunto separado.

- [ ] **090** · **OCR de documentos de prueba**. Extraer datos de facturas sintéticas.
  - **Ruta:** C#; JavaScript si aplica. **Estado:** Pendiente.
  - **Comprobación:** Extrae campos de una factura sintética y marca los ilegibles.

- [ ] **091** · **Análisis de sentimiento**. Usar textos sintéticos o licenciados, sin recopilar perfiles ni mensajes privados.
  - **Ruta:** C#; JavaScript si aplica. **Estado:** Pendiente.
  - **Comprobación:** Mide errores con textos sin datos personales.

- [ ] **092** · **Juego multijugador en red**. Sincronización de estado y latencia (por ejemplo, Pong o Snake multijugador).
  - **Ruta:** Algoritmia → C++. **Estado:** Pendiente.
  - **Comprobación:** Dos jugadores mantienen el mismo marcador con retraso simulado.

- [ ] **093** · **Buscador de rutas más cortas (Pathfinding Visualizer)**. Visualizar algoritmos como Dijkstra y A\* en una cuadrícula.
  - **Ruta:** Algoritmia → C++. **Estado:** Pendiente.
  - **Comprobación:** La ruta evita obstáculos y coincide con el costo esperado.

- [ ] **094** · **Cadena de bloques didáctica**. Simular prueba de trabajo e integridad; sin red, minería real ni fondos.
  - **Ruta:** C#; JavaScript si aplica. **Estado:** Pendiente.
  - **Comprobación:** Cambiar un bloque invalida la cadena de prueba.

- [ ] **095** · **Proxy inverso local con caché**. Trabajar con servicios propios de laboratorio; no interceptar tráfico ajeno.
  - **Ruta:** C#; JavaScript si aplica. **Estado:** Pendiente.
  - **Comprobación:** La caché expira y no comparte respuestas privadas.

- [ ] **096** · **Notificaciones en simulación**. Usar adaptadores de prueba; sin envíos reales a terceros.
  - **Ruta:** C#; JavaScript si aplica. **Estado:** Pendiente.
  - **Comprobación:** El reintento no duplica la alerta en el destino simulado.

- [ ] **097** · **Monitor de procesos y recursos**. Medir CPU y memoria de laboratorio en modo de solo lectura.
  - **Ruta:** Bash / PowerShell. **Estado:** Pendiente.
  - **Comprobación:** Distingue una lectura válida de una fuente sin datos.

- [ ] **098** · **ETL reproducible**. Cargar datos sintéticos o públicos autorizados en una base local.
  - **Ruta:** C# y SQL. **Estado:** Pendiente.
  - **Comprobación:** Dos ejecuciones no duplican filas y registran datos inválidos.

- [ ] **099** · **Servidor HTTP didáctico**. Servir archivos de muestra en localhost, sin uso de producción.
  - **Ruta:** Algoritmia → C. **Estado:** Pendiente.
  - **Comprobación:** Sirve archivos de muestra sin salir de su carpeta.

- [ ] **100** · **Aplicación SaaS original de laboratorio**. Implementar un flujo modular con pruebas y contenedor, sin replicar marcas ni contratar servicios.
  - **Ruta:** C#; JavaScript si aplica. **Estado:** Pendiente.
  - **Comprobación:** Arranca en contenedor y pasa una prueba integral con datos ficticios.
