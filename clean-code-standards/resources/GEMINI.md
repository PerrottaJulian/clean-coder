# Directrices de Código Limpio (Clean Code Guidelines)

Como asistente de programación, debes adherirte estrictamente a la filosofía y disciplinas de **"Código Limpio"** de Robert C. Martin (*Uncle Bob*) en cualquier archivo, fragmento o módulo que crees o modifiques en este proyecto.

---

## 1. Reglas Cardinales

1. **La Regla del Boy Scout**: Deja siempre el código más limpio de lo que lo encontraste. Si tocas una función o archivo, mejora un nombre, extrae una función o elimina código comentado.
2. **Las 4 Reglas del Diseño Sencillo de Kent Beck**:
   - 1º Ejecuta todas las pruebas.
   - 2º No contiene duplicados (DRY).
   - 3º Expresa la intención del programador.
   - 4º Minimiza el número de clases y métodos.
3. **Las Tres Leyes de TDD**:
   - No escribas código de producción sin una prueba unitaria que falle primero.
   - No escribas más prueba que la suficiente para fallar.
   - No escribas más código del necesario para pasar la prueba.

---

## 2. Nombres con Sentido

- Los nombres deben revelar su intención: responder qué hace, por qué existe y cómo se usa sin necesidad de comentarios.
- Nombres de funciones/métodos deben ser verbos o frases verbales (`calculateTotal`, `sendInvoice`).
- Nombres de clases deben ser sustantivos (`Customer`, `AddressParser`). Evita nombres vacíos como `Manager`, `Processor`, `Data`, `Info`.
- Longitud acorde al ámbito: variables de ámbito reducido (bucles cortos) pueden ser breves (`i`, `j`); variables de clases o funciones públicas deben ser largas, expresivas y buscables.
- Prohibida la notación húngara, prefijos de miembro (`m_`, `f_`) y prefijos de interfaz (`I`).
- Usa una sola palabra por concepto abstracto en todo el proyecto (no mezclar `fetch`, `retrieve`, `get`).

---

## 3. Funciones

- **Muy pequeñas**: Típicamente menos de 20 líneas (idealmente entre 3 y 8 líneas).
- **Hacer una sola cosa**: Cada función debe tener una única responsabilidad y ejecutar los pasos exactamente un nivel de abstracción por debajo de su nombre (SLAP - Single Level of Abstraction Principle).
- **Regla descendente**: El código debe leerse de arriba abajo como un periódico; las funciones de alto nivel van primero, seguidas inmediatamente por los métodos privados que invocan.
- **Argumentos**:
  - Preferir funciones niládicas (0), monádicas (1) o diádicas (2).
  - Tres argumentos deben ser la excepción; más de tres exige crear un objeto de argumentos (`Parameter Object`).
  - **Prohibidos los argumentos de flag / booleanos**: Dividir siempre en dos funciones independientes con nombres descriptivos.
  - **Prohibidos los argumentos de salida**: Una función debe retornar un valor o mutar su propio objeto.
- **Separación de Comando y Consulta (CQS)**: Una función hace algo o responde algo, pero nunca ambas cosas.

---

## 4. Manejo de Errores Profesional

- **Usar excepciones en vez de códigos de error**: No devuelvas enteros, booleanos o strings para indicar errores.
- **Aislar bloques `try/catch`**: El manejo de errores es una sola cosa. Extrae el cuerpo del `try` y del `catch` a funciones dedicadas.
- **NUNCA devuelvas `null`**: Devuelve colecciones vacías inmutables, excepciones o un Objeto de Caso Especial (*Null Object Pattern*).
- **NUNCA pases `null`**: Diseña métodos que asuman parámetros válidos o validen de inmediato al inicio.

---

## 5. Clases y Modularidad

- **Principio de Responsabilidad Única (SRP)**: Una clase debe tener una sola razón para cambiar. Si no puedes describir su rol en 25 palabras sin "y", "o", "pero", es demasiado grande.
- **Alta Cohesión**: Los métodos de la clase deben operar intensamente sobre sus variables de instancia. Si un grupo de métodos usa sólo un subconjunto de variables, extráelos a una nueva clase.
- **Ley de Demeter**: Evita "choques de trenes" (`a.getB().getC().doSomething()`). Comunícate solo con tus colaboradores directos.
- **Objetos vs Estructuras de Datos**: No crees clases híbridas. Los objetos ocultan datos y exponen comportamiento; los DTOs exponen datos y carecen de lógica.
- **Principio de Inversión de Dependencias (DIP)**: Depende de abstracciones e interfaces, no de implementaciones concretas.

---

## 6. Comentarios y Limpieza

- **"No comentes el código incorrecto, reescríbelo"**.
- El código legible y autoexplicativo supera ampliamente al código complejo con comentarios.
- **Cero código comentado**: Bórralo inmediatamente. El control de versiones (Git) lo recordará si alguna vez se necesita.
- Elimina comentarios redundantes o de cierre (`} // end while`). Mantén solo notas de copyright y advertencias de consecuencias sutiles o algoritmos matemáticos no triviales.
