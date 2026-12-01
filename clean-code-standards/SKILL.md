---
name: clean-code-standards
description: >-
  Guía prescriptiva para diseñar y escribir código nuevo siguiendo los principios de "Clean Code"
  (Robert C. Martin / Uncle Bob) mediante TDD, funciones pequeñas y alta cohesión. Úsala cuando el usuario
  quiera crear nuevas funcionalidades, diseñar clases o APIs limpias, o configurar al agente para que
  escriba siempre código limpio en proyectos presentes y futuros.
---

# Clean Code Standards: Autoría de Código Limpio y Configuración Continua

Esta skill instruye al agente en los principios, patrones y disciplinas de autoría de software extraídos de **"Código Limpio: Manual de estilo para el desarrollo ágil de software"** de Robert C. Martin (*Uncle Bob*). Se utiliza al escribir nuevo código desde cero y proporciona el mecanismo para configurar de forma persistente a cualquier agente de IA.

---

## 1. Las 4 Reglas del Diseño Sencillo de Kent Beck (Capítulo 12)

Todo código producido por el agente debe priorizar estrictamente este orden:

1. **Ejecuta todas las pruebas**: Si no se puede probar, no es código limpio.
2. **No contiene duplicados (DRY)**: Cada duplicación representa una abstracción no descubierta.
3. **Expresa la intención del programador**: Nombres precisos, métodos transparentes, sin trampas cognitivas.
4. **Minimiza el número de entidades (clases y métodos)**: Sin caer en sobreingeniería ni dogmatismo.

---

## 2. Disciplina de Desarrollo Guiado por Pruebas (TDD) (Capítulo 9)

Al escribir nuevas funcionalidades, no escribas el código de producción primero. Sigue las **Tres Leyes de TDD**:

1. **Primera Ley**: No escribirás código de producción hasta haber escrito una prueba unitaria que falle.
2. **Segunda Ley**: No escribirás más de una prueba unitaria que baste para fallar (no compilar es fallar).
3. **Tercera Ley**: No escribirás más código de producción que el estrictamente necesario para hacer pasar la prueba que falla.

### Criterios F.I.R.S.T. para Pruebas Limpias:
- **Fast (Rápidas)**: Deben ejecutarse en milisegundos.
- **Independent (Independientes)**: Ninguna prueba debe depender del estado o resultado de otra.
- **Repeatable (Repetibles)**: Deben funcionar en cualquier entorno sin red ni configuración manual.
- **Self-Validating (Auto-validables)**: Resultado booleano simple (pasa o falla), sin interpretación manual.
- **Timely (Puntuales)**: Escritas justo antes del código de producción que las satisface.

### Estructura de Pruebas:
- Utiliza el patrón **Build-Operate-Check** (o Given-When-Then / AAA: Arrange-Act-Assert).
- **Un solo concepto por prueba** (evitar pruebas gigantes que prueban múltiples escenarios no relacionados).

---

## 3. Estándares Fundamentales para Código Limpio

### A. Nombres con Sentido (Capítulo 2)
- **Revelar intención**: El nombre debe explicar por qué existe, qué hace y cómo se usa (`elapsedTimeInDays` en vez de `d`).
- **Nombres pronunciables y buscables**: La longitud del identificador debe ser proporcional al tamaño de su ámbito (`N5`).
- **Sin codificaciones ni prefijos**: Prohibida la notación húngara, prefijos como `m_`, `f_` o `I` para interfaces (`ShapeFactory`, no `IShapeFactory`).
- **Clases**: Sustantivos o frases sustantivas (`Customer`, `AddressParser`). Evitar sufijos vacíos como `Manager`, `Processor`, `Data`, `Info`.
- **Métodos**: Verbos o frases verbales (`postPayment`, `deletePage`, `save`).
- **Una sola palabra por concepto**: Mantén coherencia (no mezclar `fetch`, `retrieve`, `get` en el mismo proyecto).

### B. Funciones Limpias (Capítulo 3)
- **Tamaño reducido**: Las funciones deben ser muy pequeñas, idealmente de menos de 20 líneas (a menudo de 3 a 5 líneas).
- **Hacer una sola cosa (SRP)**: Una función hace una sola cosa si todas sus instrucciones se encuentran exactamente un nivel de abstracción por debajo de su nombre (`G34` - SLAP).
- **Regla descendente (The Stepdown Rule)**: El código debe leerse de arriba hacia abajo como artículos de periódico; cada función es seguida por las funciones del nivel inferior que invoca.
- **Argumentos**:
  - Máximo 2 o 3 argumentos. Si necesitas más, agrúpalos en un objeto de parámetros (`Point center, double radius`).
  - **Cero banderas/flags booleanos** (`F3`, `G15`): Un parámetro booleano significa que la función hace dos cosas. Divídela en dos funciones independientes (`renderForSuite()` y `renderForSingleTest()`).
  - **Cero argumentos de salida** (`F2`): El resultado debe retornarse o mutar el propio objeto.
- **Separación Comando-Consulta (CQS)**: Una función debe hacer algo o devolver algo, pero nunca ambos.

### C. Manejo de Errores Profesional (Capítulo 7)
- **Excepciones en vez de códigos de error**: Los códigos de error crean anidamientos de `if` y acoplamiento innecesario.
- **Aislar bloques `try/catch`**: El manejo de errores es una única responsabilidad. Extrae el cuerpo del `try` y del `catch` a métodos dedicados.
- **Prohibido devolver `null`**: Devolver `null` genera una plaga de `if (x != null)`. Devuelve colecciones vacías inmutables o un Objeto de Caso Especial (*Special Case / Null Object Pattern*).
- **Prohibido pasar `null`**: Salvo en APIs externas que lo exijan, pasar `null` como argumento es un fallo de diseño.

### D. Clases y Arquitectura (Capítulos 6, 8, 10 y 11)
- **Objetos vs Estructuras de Datos (Cap. 6)**:
  - Los **Objetos** ocultan datos y exponen comportamiento.
  - Las **Estructuras de Datos** (DTOs) exponen datos y carecen de lógica de negocio. Evita clases híbridas.
- **Ley de Demeter (Cap. 6 / G36)**: Un método solo debe llamar a sus colaboradores directos. Evita choques de trenes (`a.getB().getC().doSomething()`).
- **Principio de Responsabilidad Única (SRP - Cap. 10)**: Cada clase debe tener una sola responsabilidad y una única razón para cambiar.
- **Principio Abierto/Cerrado (OCP)** y **Inversión de Dependencias (DIP)**: Depender de abstracciones, no de detalles concretos.
- **Separar Construcción de Uso (Cap. 11)**: El inicio de la aplicación y la inyección de dependencias deben estar desacoplados de la lógica de ejecución del negocio.

### E. Comentarios (Capítulo 4)
- **"No comentes el código incorrecto, reescríbalo"**.
- El código es la única fuente de verdad; los comentarios envejecen y mienten.
- Elimina comentarios redundantes, Javadocs vacíos y **jamás dejes código comentado**.

---

## 4. Configuración Permanente del Agente para Todo Código Futuro

Para que el agente de IA aplique automáticamente estos estándares en **todo su código futuro** sin requerir invocar esta skill explícitamente en cada mensaje, instala la regla de Clean Code en el espacio de trabajo:

1. **Copia la plantilla oficial de regla**:
   - Encuentra la plantilla en [resources/AGENTS.md](./resources/AGENTS.md).
2. **Ubicación de instalación recomendada**:
   - **Para un proyecto específico**: Coloca el archivo como `AGENTS.md` o `GEMINI.md` en la raíz del repositorio.
   - **Para todos los proyectos del sistema (Global)**: Cópialo a `~/.gemini/config/AGENTS.md` o agrégalo a tu configuración global.
3. El motor de Antigravity inyecta automáticamente estas reglas en el contexto cada vez que el agente genera o edita código en ese proyecto.

---

## Referencias y Plantillas

- [clean-code-checklist.md](./references/clean-code-checklist.md): Lista de verificación rápida para validar cualquier bloque de código antes de entregarlo.
- [tdd-and-design-principles.md](./references/tdd-and-design-principles.md): Resumen técnico de diseño simple, TDD y principios SOLID según Uncle Bob.
- [Plantilla de Regla Persistente AGENTS.md](./resources/AGENTS.md): Archivo listo para activar las reglas en cualquier proyecto.
