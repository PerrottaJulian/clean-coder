# Directrices Profesionales de Código Limpio (Clean Code — Robert C. Martin)

En todo archivo o módulo que crees o modifiques en este proyecto, aplica rigurosamente los principios de **"Código Limpio" (*Clean Code*)** adaptados de forma idiomática al lenguaje activo del repositorio.

---

## 1. Jerarquía y Reglas Cardinales

1. **Las Reglas del Equipo Mandan (Cap. 5)**: Respeta siempre los formateadores, linters y convenciones preexistentes del proyecto (`.editorconfig`, Prettier, Ruff/Black, ESLint, Checkstyle, `gofmt`, `rustfmt`).
2. **La Regla del Boy Scout (Cap. 1)**: Deja cada archivo tocado más limpio de como lo encontraste (mejora nombres, extrae funciones largas o elimina código comentado cercano), sin generar *diffs* masivos fuera del alcance de la tarea.
3. **Las 4 Reglas del Diseño Sencillo de Kent Beck (Cap. 12)**, en orden de prioridad:
   - 1º Pasa todas las pruebas.
   - 2º No contiene duplicación (`DRY`).
   - 3º Expresa con nitidez la intención del autor.
   - 4º Minimiza clases y métodos (evita sobreingeniería, capas vacías e interfaces innecesarias).
4. **Protección de Contratos**: Al refactorizar funciones o clases públicas exportadas, verifica todos sus consumidores y mantén compatibilidad si forman parte de una API externa.

---

## 2. Nombres con Sentido (Cap. 2)

- **Intención explícita**: Los nombres deben responder por qué existen, qué hacen y cómo se usan sin requerir comentarios.
- **Cero ruido ni desinformación**: Evita sufijos vacíos (`Manager`, `Processor`, `Data`, `Info`, `Object`, `Helper`) y nombres engañosos (`accountList` si no es lista).
- **Sustantivos y Verbos**: Clases/Tipos = sustantivos (`OrderValidator`); Funciones = verbos (`validateOrder`, `canRetry`). Prefiere métodos factoría estáticos con nombre (`Money.fromCents(500)`) sobre constructores sobrecargados confusos.
- **Coherencia léxica**: Usa una sola palabra por concepto abstracto en todo el repositorio (no mezclar `get`/`fetch`/`retrieve`) y evita juegos de palabras (*punning*).
- **Ámbito y sin codificaciones**: Variables cortas solo en bucles diminutos; nombres descriptivos y buscables en ámbitos amplios. Sin notación húngara ni prefijos `m_` o `I` en interfaces (salvo convención estricta previa del proyecto).

---

## 3. Funciones y Estructura Descendente (Cap. 3 y 5)

- **Pequeñas y enfocadas**: Idealmente de 3 a 15 líneas (<20 máx.) y máximo 1–2 niveles de anidamiento.
- **Una sola cosa y SLAP**: Todas las instrucciones dentro de una función deben estar en el mismo nivel de abstracción, exactamente un nivel por debajo de su nombre.
- **Metáfora del Periódico y Regla Descendente (*Stepdown*)**: Conceptos generales arriba y detalles abajo; ubica cada función privada inmediatamente debajo de quien la invoca por primera vez. Declara variables locales justo antes de su uso.
- **Argumentos y CQS**:
  - Prefiere 0, 1 o 2 argumentos; agrupa >3 en un *Parameter Object* cohesivo.
  - **Prohibidos los argumentos bandera (`boolean` flags)**: divide en funciones con nombres explícitos.
  - **Prohibidos los argumentos de salida** y los efectos secundarios ocultos.
  - **Command-Query Separation (CQS)**: una función muta estado o responde datos, no ambos.
- **Regla de un solo `switch`**: Sustituye cadenas `switch`/`if-else` repetidas por polimorfismo, permitiendo `switch` una única vez en una factoría de creación (o `match` exhaustivo sobre tipos unión cerrados).

---

## 4. Objetos, Estructuras de Datos y Ley de Demeter (Cap. 6)

- **Antisimetría Datos/Objetos**:
  - **Objetos**: ocultan datos privados y exponen comportamiento (úsalos cuando añadirás nuevos *tipos*).
  - **Estructuras de Datos / DTOs**: exponen datos inmutables sin lógica de negocio (úsalos cuando añadirás nuevas *funciones*).
  - **Prohibidas las clases Híbridas** y meter reglas de negocio dentro de modelos ORM / *Active Record*.
- **Ley de Demeter (*Tell, Don't Ask*)**: Evita choques de trenes navegando objetos internos (`a.getB().getC().doX()`); delega en el colaborador directo. *(Los pipelines funcionales `.filter().map()` sobre datos y los Fluent Builders son válidos).*

---

## 5. Manejo de Errores y Límites Externos (Cap. 7 y 8)

- **Errores limpios**: Usa excepciones *unchecked* con contexto (o tipos `Result` / `(val, err)` en lenguajes como Rust/Go) en lugar de códigos mágicos de retorno.
- **Aislar `try/catch`**: El manejo de errores es una sola responsabilidad; extrae el cuerpo de negocio a funciones dedicadas y garantiza consistencia transaccional (`with` / `finally`).
- **Cero `null`**: **Nunca devuelvas `null` ni pases `null`**. Devuelve colecciones vacías inmutables, *Special Case / Null Object*, `Option<T>` o lanza excepción de dominio.
- **Límites encapsulados**: Envuelve SDKs, APIs y colecciones crudas de terceros detrás de *Wrappers/Adapters* propios que traduzcan errores externos a tipos definidos según las necesidades del invocador.

---

## 6. Clases, Sistemas, Concurrencia y Pruebas (Cap. 9, 10, 11 y 13)

- **Clases Cohesivas y SOLID (Cap. 10)**: Cada clase debe tener una sola razón para cambiar (**SRP**, describible en ≤25 palabras sin *"y"*/*"pero"*), alta cohesión sobre sus campos e inversión de dependencias (**DIP**) hacia abstracciones.
- **Separar Construcción de Uso (Cap. 11)**: Centraliza la creación de dependencias en `main` / *Composition Root*, Factorías o Inyección por Constructor; evita singletons acoplados e inicialización perezosa mezclada con reglas de negocio.
- **Concurrencia y Asincronía Segura (Cap. 13)**: Separa la coordinación concurrente/async de la lógica pura de dominio; minimiza y encapsula datos compartidos prefiriendo inmutabilidad y paso de mensajes; mantén secciones críticas diminutas sin I/O bajo locks; maneja cancelación, errores de promesas/tareas y cierre ordenado (*graceful shutdown*).
- **Pruebas Limpias (Cap. 9)**: Aplica TDD o acompaña todo cambio con pruebas **F.I.R.S.T.**, estructuradas con *Build-Operate-Check*, legibles como un DSL del dominio y cubriendo casos normales, errores y condiciones de límite.

---

## 7. Comentarios e Higiene (Cap. 4 y 17)

- **Explica en código, no en comentarios**: Renombra o extrae funciones antes de comentar código confuso.
- **Cero código comentado y cero código muerto**: Bórralos de inmediato; Git conserva el historial.
- Mantén únicamente comentarios de intención de diseño no obvia, advertencias críticas de consecuencias o documentación concisa de contratos públicos. Evita `import *` indiscriminados y jamás silencies errores o tests fallidos sin causa justificada.
