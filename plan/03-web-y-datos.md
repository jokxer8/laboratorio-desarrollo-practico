# Nivel 3 · Web, API y bases de datos

[Volver al Plan Maestro](../PLAN-MAESTRO.md)

Casos de mercado: aplicaciones locales, interfaces y datos.

## Lista de desarrollos

- [ ] **051** · **App del clima**. Consumir una API meteorológica y mostrar pronóstico por ciudad.
  - **Ruta:** C#; JavaScript si aplica. **Estado:** Pendiente.
  - **Comprobación:** Muestra pronóstico de muestra y comunica un fallo de conexión.

- [ ] **052** · **Conversor de divisas en tiempo real**. Usando tasas de cambio actualizadas vía API.
  - **Ruta:** C#; JavaScript si aplica. **Estado:** Pendiente.
  - **Comprobación:** Muestra fecha de tasa y marca una tasa antigua.

- [ ] **053** · **Buscador de películas o libros**. Integrar APIs públicas (como TMDB o OpenLibrary) con filtros.
  - **Ruta:** C#; JavaScript si aplica. **Estado:** Pendiente.
  - **Comprobación:** Filtra resultados y devuelve búsquedas vacías sin error.

- [ ] **054** · **Acortador local de enlaces**. Validar destinos y expiración; no desplegar un redireccionador abierto.
  - **Ruta:** C#; JavaScript si aplica. **Estado:** Pendiente.
  - **Comprobación:** Distingue destinos válidos, desconocidos y vencidos.

- [ ] **055** · **Blog personal con CMS**. Crear, editar, publicar y comentar artículos.
  - **Ruta:** C#; JavaScript si aplica. **Estado:** Pendiente.
  - **Comprobación:** Un borrador no es visible hasta publicarlo.

- [ ] **056** · **Autenticación y sesiones**. Probar roles, acceso y expiración en local con el componente de identidad del marco.
  - **Ruta:** C#; JavaScript si aplica. **Estado:** Pendiente.
  - **Comprobación:** Una sesión expirada o sin permiso no abre rutas restringidas.

- [ ] **057** · **API RESTful de gestión de tareas**. Endpoints documentados (GET, POST, PUT, DELETE) con códigos HTTP correctos.
  - **Ruta:** C#; JavaScript si aplica. **Estado:** Pendiente.
  - **Comprobación:** Los cambios persisten y los estados HTTP corresponden.

- [ ] **058** · **Historial de precios**. Procesar páginas de prueba propias o autorizadas, sin eludir límites de acceso.
  - **Ruta:** C#; JavaScript si aplica. **Estado:** Pendiente.
  - **Comprobación:** Detecta variaciones en páginas de prueba autorizadas.

- [ ] **059** · **Lector de noticias (Agregador RSS)**. Unificar titulares de distintas fuentes en un solo panel.
  - **Ruta:** C#; JavaScript si aplica. **Estado:** Pendiente.
  - **Comprobación:** Dos fuentes de muestra no duplican un artículo.

- [ ] **060** · **Pokedex interactiva**. Consumir PokeAPI con paginación, búsqueda y detalles de estadísticas.
  - **Ruta:** C#; JavaScript si aplica. **Estado:** Pendiente.
  - **Comprobación:** Pagina resultados y comunica un fallo simulado.

- [ ] **061** · **Tablero Kanban (estilo Trello)**. Arrastrar y soltar tarjetas entre columnas con guardado en BD.
  - **Ruta:** C#; JavaScript si aplica. **Estado:** Pendiente.
  - **Comprobación:** Una tarjeta conserva su columna después de recargar.

- [ ] **062** · **Sistema de reservas de citas**. Calendario con disponibilidad horaria y prevención de cruces.
  - **Ruta:** C# y SQL. **Estado:** Pendiente.
  - **Comprobación:** Dos intentos sobre la misma cita dejan una sola reserva.

- [ ] **063** · **Plataforma de encuestas en vivo**. Crear formularios y visualizar resultados en gráficos.
  - **Ruta:** C#; JavaScript si aplica. **Estado:** Pendiente.
  - **Comprobación:** El gráfico coincide con el recuento de respuestas válidas.

- [ ] **064** · **Galería con almacenamiento local**. Probar cargas y miniaturas en local; nube opcional sin costo adicional.
  - **Ruta:** C#; JavaScript si aplica. **Estado:** Pendiente.
  - **Comprobación:** Genera miniatura y rechaza un archivo inválido.

- [ ] **065** · **Buscador de recetas por ingredientes**. Filtrar comidas según lo que el usuario tiene disponible.
  - **Ruta:** C#; JavaScript si aplica. **Estado:** Pendiente.
  - **Comprobación:** Aplica la regla de ingredientes a recetas de prueba.

- [ ] **066** · **Rastreador de hábitos (Habit Tracker)**. Calendario visual de rachas diarias.
  - **Ruta:** C#; JavaScript si aplica. **Estado:** Pendiente.
  - **Comprobación:** La racha se interrumpe sin borrar el historial.

- [ ] **067** · **Panel de administración (Dashboard)**. Gráficos de ventas, usuarios activos y exportación de reportes.
  - **Ruta:** C# y SQL. **Estado:** Pendiente.
  - **Comprobación:** La gráfica y la exportación cuadran con datos sintéticos.

- [ ] **068** · **Sistema de tickets de soporte**. Estados (abierto, en proceso, cerrado), prioridades y asignación.
  - **Ruta:** C#; JavaScript si aplica. **Estado:** Pendiente.
  - **Comprobación:** Un ticket respeta sus transiciones y conserva historial.

- [ ] **069** · **Clon básico de Pastebin**. Compartir fragmentos de código con resaltado de sintaxis y expiración.
  - **Ruta:** C#; JavaScript si aplica. **Estado:** Pendiente.
  - **Comprobación:** Un fragmento vencido ya no se muestra.

- [ ] **070** · **Bot de comandos en simulación**. Validar respuestas sin publicar mensajes ni notificaciones reales.
  - **Ruta:** C#; JavaScript si aplica. **Estado:** Pendiente.
  - **Comprobación:** Un comando produce una respuesta sin enviar mensajes reales.

- [ ] **071** · **Monitor de disponibilidad local**. Consultar servicios propios de prueba; enviar alertas a un destino simulado.
  - **Ruta:** Bash / PowerShell. **Estado:** Pendiente.
  - **Comprobación:** Una caída simulada produce un solo aviso por incidente.

- [ ] **072** · **Gestor de suscripciones**. Alertas antes de fechas de renovación y cálculo de gasto anual.
  - **Ruta:** C# y SQL. **Estado:** Pendiente.
  - **Comprobación:** Calcula gasto anual y detecta renovación con reloj de prueba.

- [ ] **073** · **Catálogo comercial con pago de prueba**. Simular pagos sin cargos ni datos bancarios reales.
  - **Ruta:** C#; JavaScript si aplica. **Estado:** Pendiente.
  - **Comprobación:** Confirma y rechaza compras sin generar cargos.

- [ ] **074** · **Foro o tablero de discusión**. Hilos anidados, votos positivos/negativos y moderación básica.
  - **Ruta:** C#; JavaScript si aplica. **Estado:** Pendiente.
  - **Comprobación:** Votos y moderación quedan registrados sin duplicados.

- [ ] **075** · **Generador de portafolio dinámico**. Leer proyectos desde la API de GitHub y mostrarlos en una web.
  - **Ruta:** C#; JavaScript si aplica. **Estado:** Pendiente.
  - **Comprobación:** Con datos de prueba muestra proyectos y reporta fallos.
