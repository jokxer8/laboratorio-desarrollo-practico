# Nivel 1 · Fundamentos y lógica

[Volver al Plan Maestro](../PLAN-MAESTRO.md)

Aprendizaje: entradas, valores, decisiones y ciclos.

## Lista de desarrollos

- [ ] **001** · **Calculadora básica**. Suma, resta, multiplicación y división por consola.
  - **Ruta:** 11 rutas publicadas. **Estado:** [Publicado: 6 ejecutadas, 1 revisada manualmente y 4 pendientes](../VERIFICACION.md).
  - **Comprobación:** 10 y 4 produce 14, 6, 40 y 2.5; divisor cero controlado.

- [x] **002** · **Conversor de unidades**. Primera entrega: temperatura (Celsius, Fahrenheit y Kelvin). Longitud y peso quedan como extensiones opcionales.
  - **Ruta:** [C#](../lenguajes/csharp/03-conversor-temperatura/README.md). **Estado:** Validado: [22 comprobaciones aprobadas](https://github.com/jokxer8/laboratorio-desarrollo-practico/actions/runs/50339080939).
  - **Comprobación:** 0 °C da 32 °F y 273,15 K; verifica ida y vuelta y rechaza temperaturas por debajo del cero absoluto.

- [ ] **003** · **Verificador de palíndromos**. Comprobar si una palabra o frase se lee igual al revés.
  - **Ruta:** Algoritmia → C. **Estado:** Pendiente.
  - **Comprobación:** Reconoce «Anita lava la tina» sin espacios ni mayúsculas.

- [ ] **004** · **Generador de contraseñas**. Usar el generador criptográfico de la plataforma, con ejemplos desechables.
  - **Ruta:** C#. **Estado:** Pendiente.
  - **Comprobación:** Cumple longitud y clases solicitadas; rechaza configuraciones imposibles.

- [ ] **005** · **Contador de palabras y caracteres**. Analizar un texto ingresado por el usuario.
  - **Ruta:** C#. **Estado:** Pendiente.
  - **Comprobación:** Los espacios repetidos no cuentan como palabras vacías.

- [ ] **006** · **Adivina el número**. Juego donde la computadora elige un número y da pistas ("mayor" o "menor").
  - **Ruta:** Algoritmia → C++. **Estado:** Pendiente.
  - **Comprobación:** Las pistas son correctas y el contador coincide con los intentos.

- [ ] **007** · **Piedra, papel o tijera**. Juego contra la máquina con marcador de victorias.
  - **Ruta:** Algoritmia → C++. **Estado:** Pendiente.
  - **Comprobación:** Se verifican empate, victoria y derrota con marcador.

- [ ] **008** · **Calculadora de IMC**. Practicar unidades y validación; no es una herramienta de diagnóstico.
  - **Ruta:** C#. **Estado:** Pendiente.
  - **Comprobación:** Calcula con unidades explícitas y rechaza altura cero.

- [ ] **009** · **Simulador de lanzamiento de dados**. Estadísticas tras *N* lanzamientos.
  - **Ruta:** Algoritmia → C. **Estado:** Pendiente.
  - **Comprobación:** Las frecuencias suman N; una semilla de prueba reproduce el resultado.

- [ ] **010** · **Verificador de números primos**. Determinar si un número es primo y listar los primeros *N*.
  - **Ruta:** Algoritmia → C. **Estado:** Pendiente.
  - **Comprobación:** 0 y 1 no son primos; 2 sí.

- [ ] **011** · **Secuencia de Fibonacci**. Generar la serie de forma iterativa y recursiva.
  - **Ruta:** Algoritmia → C. **Estado:** Pendiente.
  - **Comprobación:** Las versiones iterativa y recursiva coinciden en entradas pequeñas.

- [ ] **012** · **Factorial de un número**. Cálculo con validación de números negativos.
  - **Ruta:** Algoritmia → C. **Estado:** Pendiente.
  - **Comprobación:** 0! vale 1; rechaza negativos y desbordamiento.

- [ ] **013** · **FizzBuzz**. El clásico ejercicio de divisibilidad por 3 y 5.
  - **Ruta:** Algoritmia → C. **Estado:** Pendiente.
  - **Comprobación:** 15 da FizzBuzz; 3 y 5 se distinguen.

- [ ] **014** · **Conversor de números romanos**. De decimal a romano y viceversa.
  - **Ruta:** C#. **Estado:** Pendiente.
  - **Comprobación:** 1994 y MCMXCIV convierten en ambos sentidos.

- [ ] **015** · **Calculadora de propinas**. Dividir cuentas entre varias personas con porcentaje configurable.
  - **Ruta:** C#. **Estado:** Pendiente.
  - **Comprobación:** El reparto a centavos conserva el total.

- [ ] **016** · **Reloj digital y cronómetro**. En consola o interfaz simple.
  - **Ruta:** C#. **Estado:** Pendiente.
  - **Comprobación:** El cronómetro no cuenta el tiempo en pausa.

- [ ] **017** · **Temporizador Pomodoro**. Ciclos de trabajo y descanso con alertas.
  - **Ruta:** C#. **Estado:** Pendiente.
  - **Comprobación:** Un ciclo breve produce un aviso por transición.

- [ ] **018** · **Ordenamiento manual**. Implementar *Bubble Sort* o *Selection Sort* sin usar funciones nativas.
  - **Ruta:** Algoritmia → C. **Estado:** Pendiente.
  - **Comprobación:** Ordena una lista con repetidos sin perder datos.

- [ ] **019** · **Búsqueda binaria**. Encontrar un elemento en una lista ordenada.
  - **Ruta:** Algoritmia → C. **Estado:** Pendiente.
  - **Comprobación:** Encuentra los extremos y detecta una ausencia.

- [ ] **020** · **Cifrado César**. Practicar transformaciones de cadenas; no protege información.
  - **Ruta:** Algoritmia → C. **Estado:** Pendiente.
  - **Comprobación:** Descifrar devuelve el original; no es seguridad real.

- [ ] **021** · **Dígito de control con Luhn**. Usar números ficticios; no se recogen datos de tarjetas reales.
  - **Ruta:** C#. **Estado:** Pendiente.
  - **Comprobación:** Un dígito de control alterado se detecta con números ficticios.

- [ ] **022** · **Generador de acrónimos**. Extraer iniciales de una frase.
  - **Ruta:** Algoritmia → C. **Estado:** Pendiente.
  - **Comprobación:** Separaciones múltiples no generan letras vacías.

- [ ] **023** · **Calculadora de edad exacta**. En años, meses y días a partir de una fecha de nacimiento.
  - **Ruta:** C#. **Estado:** Pendiente.
  - **Comprobación:** Rechaza fecha futura y verifica un caso bisiesto.

- [ ] **024** · **Simulador de cajero automático (ATM)**. Consultar saldo, depositar y retirar con validación.
  - **Ruta:** C#. **Estado:** Pendiente.
  - **Comprobación:** Un retiro inválido no cambia el saldo ficticio.

- [ ] **025** · **Juego del Ahorcado (Hangman)**. Con límite de intentos y dibujo ASCII por consola.
  - **Ruta:** Algoritmia → C++. **Estado:** Pendiente.
  - **Comprobación:** Repetir una letra no gasta otro intento.
