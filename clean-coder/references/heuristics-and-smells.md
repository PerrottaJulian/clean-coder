# Catálogo Completo de Síntomas, Olores y Heurísticas de Clean Code

Referencia exhaustiva basada en el **Capítulo 17** de *"Código Limpio"* de Robert C. Martin (*los 66 códigos oficiales*), ampliada con los olores estructurales de **Objetos/Datos (Cap. 6)**, **Errores y Límites (Cap. 7–8)**, **Sistemas (Cap. 11)** y **Concurrencia (Cap. 13)**, más criterios pragmáticos para lenguajes modernos.

---

## 1. Comentarios (`C1–C5` — Cap. 4 y 17)

- **C1: Información inapropiada**: Historiales de cambios, autores (`/* Added by X */`), tickets o metadatos que pertenecen a Git/issue-tracker. *Acción*: Eliminar.
- **C2: Comentario obsoleto**: Comentario que contradice o quedó desfasado respecto al código actual. *Acción*: Eliminar o actualizar de inmediato; el código es la fuente de verdad.
- **C3: Comentario redundante**: Explica algo que el código ya dice por sí solo (`i++; // incrementa i`, Javadocs `@param id el id`, comentarios de cierre `} // end if`, separadores `// ==== Actions ====`). *Acción*: Borrar.
- **C4: Comentario mal escrito**: Murmullos ambiguos, faltas ortográficas o explicaciones confusas. *Acción*: Si el comentario es legítimo (intención de diseño, advertencia de consecuencias como thread-safety/performance, clarificación de API externa o licencia), redactarlo con precisión quirúrgica; si compensa mal código, refactorizar el código y borrar el comentario.
- **C5: Código comentado**: Bloques de código desactivados con `//`, `#` o `/* */`. *Acción*: **Borrar siempre**. Git conserva el historial completo.

---

## 2. Entorno (`E1–E2` — Cap. 17)

- **E1: La generación requiere más de un paso**: Compilar o empaquetar el sistema exige pasos manuales oscuros o scripts desconectados. *Acción*: Automatizar en un único comando reproducible (`npm run build`, `cargo build`, `mvn package`, `make build`).
- **E2: Las pruebas requieren más de un paso**: Correr los tests unitarios exige levantar servicios manuales o múltiples comandos. *Acción*: Unificar en un solo comando rápido (`pytest`, `npm test`, `go test ./...`).

---

## 3. Funciones (`F1–F4` — Cap. 3 y 17)

- **F1: Demasiados argumentos**: Ideal 0 (niládica), 1 (monádica: pregunta, transformación o evento) o 2 (diádica). Tres (triádica) requiere fuerte justificación; **>3 (poliádica)** es un olor claro. *Acción*: Agrupar conceptos relacionados en un *Parameter Object* / estructura de opciones con nombre, o promover estado cohesivo a campos de una clase colaboradora.
- **F2: Argumentos de salida**: Mutar un parámetro de entrada para "devolver" un resultado (`appendFooter(s)`). *Acción*: Hacer que el método actúe sobre su propio receptor (`report.appendFooter()`) o retorne un nuevo valor inmutable.
- **F3: Argumentos de indicador (*Flag Arguments*)**: Pasar un `boolean` (`render(true)`) grita que la función hace al menos dos cosas distintas. *Acción*: Dividir en funciones con nombres explícitos (`renderForSuite()` y `renderForSingleTest()`). Si es API pública externa, conservar temporalmente la firma original delegando a las nuevas.
- **F4: Función muerta**: Funciones privadas o internas nunca invocadas. *Acción*: Eliminar sin miedo.

---

## 4. General (`G1–G36` — Cap. 2–17)

- **G1: Varios lenguajes en un archivo**: Mezclar desordenadamente SQL crudo gigante, HTML embebido, scripts inline, regex crípticas y código host en un mismo archivo. *Acción*: Aislar consultas, plantillas o estilos en módulos/archivos dedicados (respetando componentes idiomáticos como JSX/TSX siempre que la lógica de dominio esté separada de la vista).
- **G2: Comportamiento evidente no implementado**: Violación del *Principio de Mínima Sorpresa* (ej. `DayDate.fromString("January")` falla con `"january"` o `"jan"`). *Acción*: Implementar el comportamiento intuitivo que todo llamador razonable espera y cubrirlo con tests.
- **G3: Comportamiento incorrecto en los límites**: Asumir que si funciona para el caso medio funciona en `0`, `-1`, vacío `[]`, tamaño `1`, `MAX_INT`, cadenas vacías o zonas horarias/bisiestos. *Acción*: Auditar cada frontera condicional y escribir tests específicos (`T5`).
- **G4: Medidas de seguridad canceladas**: `@ts-ignore`, `# type: ignore` injustificados, ` linter-disable`, `except: pass` silenciosos, desactivar validaciones SSL/CSRF o marcar tests rotos con `.skip` para pasar CI. *Acción*: Restaurar la verificación y resolver la causa raíz.
- **G5: Duplicación (Violación de DRY)**:
  - *Idéntica*: bloques copiados y pegados → extraer función.
  - *Algorítmica / estructural*: `switch/if` repetidos sobre los mismos tipos → polimorfismo (`G23`).
  - *Flujo similar con pasos distintos* → *Template Method*, *Strategy* o función de orden superior.
- **G6: Código en un nivel de abstracción incorrecto**: Constantes, flags o métodos específicos de una implementación concreta metidos en una interfaz o clase base general (ej. `getPercentFull()` en una pila abstracta sin límite). *Acción*: Mover cada concepto al nivel exacto donde pertenece.
- **G7: Clases base que dependen de sus variantes**: Una superclase importa, instancia o hace `instanceof` sobre sus subclases concretas. *Acción*: Invertir con métodos abstractos/virtuales.
- **G8: Exceso de información (*Wide Interfaces*)**: Clases con decenas de métodos públicos, campos expuestos o getters/setters automáticos innecesarios. *Acción*: Ocultar datos y ayudantes internos; exponer la interfaz más estrecha posible (ISP).
- **G9: Código muerto**: Ramas `if/else` imposibles, bloques `catch` inalcanzables, variables asignadas y nunca leídas, feature flags retirados. *Acción*: Borrar.
- **G10: Separación vertical**: Variables locales declaradas a decenas de líneas de su primer uso, o funciones privadas ubicadas lejos de quien las llama. *Acción*: Declarar variables justo antes de su uso y colocar funciones ayudantes inmediatamente debajo de su primer invocador.
- **G11: Incoherencia**: Llamar `HttpResponse` en un módulo y `ResponseDto` en otro, o mezclar `delete`/`remove`/`destroy` para la misma acción conceptual. *Acción*: Unificar vocabulario en todo el proyecto.
- **G12: Desorden (*Clutter*)**: Constructores vacíos, variables temporales superfluas, imports muertos, comentarios vacíos. *Acción*: Limpiar.
- **G13: Conexiones artificiales**: Acoplar dos módulos sin relación conceptual (ej. declarar un `enum` general o función utilitaria dentro de una clase de negocio específica). *Acción*: Ubicar constantes, tipos y funciones donde pertenezcan semánticamente.
- **G14: Envidia de las características (*Feature Envy*)**: Un método pide múltiples getters a otro objeto para hacer cálculos que pertenecen a ese segundo objeto (`emp.getHours() * emp.getRate() - emp.getDeductions()`). *Acción*: Mover el cálculo al objeto dueño de los datos (`emp.calculateNetPay()`). *(Excepción legítima: cuando se usa deliberadamente una Estructura de Datos pura / Visitor / reporte externo para no acoplar formato al dominio, Cap. 6).*
- **G15: Argumentos de selector**: Generalización de `F3` para enums, enteros o strings que seleccionan el comportamiento interno de una función. *Acción*: Funciones separadas o estrategia polimórfica.
- **G16: Intención desconocida**: Expresiones condensadas ininteligibles, desplazamiento de bits sin explicar, variables `iK`, `sTmp`, `m_otCalc`. *Acción*: Extraer variables y métodos con nombres reveladores.
- **G17: Responsabilidad desubicada**: Principio de Mínima Sorpresa aplicado a dónde colocar código (ej. `PI` o una conversión de unidades declarada en una vista UI). *Acción*: Mover al módulo dueño natural del concepto.
- **G18: Elementos estáticos incorrectos**: Usar métodos estáticos (`MathUtils` falso, `HourlyPayCalculator.calculate(emp)`) cuando hay estado implícito o posibilidad real de requerir comportamiento polimórfico o dobles de prueba. *Acción*: Convertir en método de instancia del objeto apropiado o servicio inyectable.
- **G19: Usar variables explicativas**: Descomponer expresiones largas, regex con grupos o fórmulas complejas en variables intermedias inmutables bien nombradas.
- **G20: Nombres de función que digan lo que hacen**: `date.add(5)` es ambiguo (¿5 días, meses, horas? ¿muta `date` o devuelve otra?). Preferir `date.plusDays(5)` o `date.addDaysToSelf(5)`.
- **G21: Comprender el algoritmo**: Código lleno de `if` defensivos añadidos por prueba y error hasta que "pasaron los tests". *Acción*: Detenerse, entender la invariante real del algoritmo y simplificarlo hasta que sea obvio que es correcto.
- **G22: Convertir dependencias lógicas en físicas**: Un módulo *asume* el tamaño de página o formato de otro módulo copiando el supuesto en vez de consultárselo. *Acción*: Exponer una constante o método explícito (`formatter.getMaxPageSize()`).
- **G23: Polimorfismo antes que `If/Else` o `Switch/Case`**:
  - **Regla de UN SOLO SWITCH (Cap. 3 y 17)**: Se permite un `switch` únicamente si aparece **una sola vez**, enterrado en una *Abstract Factory* o punto de construcción para instanciar el objeto polimórfico correspondiente.
  - *Nota multi-lenguaje*: En lenguajes con *Algebraic Data Types* cerrados (Rust `enum`, TypeScript *discriminated unions*) donde las estructuras de datos son deliberadamente procedimentales y el compilador garantiza exhaustividad (Cap. 6 Antisimetría), `match` / `switch` exhaustivo es válido cuando es más probable añadir *nuevas funciones* que *nuevos tipos*.
- **G24: Seguir las convenciones estándar**: Respetar las convenciones idiomáticas de cada comunidad (PEP 8 en Python, `camelCase`/`PascalCase` en TS/Java, Effective Go en Go) y las reglas de equipo del repositorio.
- **G25: Sustituir números mágicos por constantes con nombre**: Reemplazar `86400`, `403`, `"ACTIVE"`, `0.21` por constantes semánticas (`SECONDS_PER_DAY`, `HTTP_FORBIDDEN`, `OrderStatus.ACTIVE`). *(No crear constantes ridículas como `TWO = 2` cuando el literal es parte intrínseca de una fórmula matemática clara como `circumference = 2 * PI * radius`, Cap. 17).*
- **G26: Precisión**: No usar `float`/`double` para dinero (usar centavos enteros o `Decimal`/`BigDecimal`); decidir explícitamente concurrencia, nulabilidad, orden de colecciones y cierre de recursos.
- **G27: Estructura sobre convención**: Hacer cumplir contratos mediante el sistema de tipos, clases abstractas o interfaces en lugar de comentarios que ruegan "por favor recuerda llamar X".
- **G28: Encapsular condicionales**: Extraer `if (timer.hasExpired() && !timer.isRecurrent())` a `if (shouldBeDeleted(timer))`.
- **G29: Evitar condicionales negativas**: Preferir `if (buffer.shouldCompact())` sobre `if (!buffer.shouldNotCompact())`.
- **G30: Las funciones sólo deben hacer una cosa**: Si puedes extraer otra función de ella con un nombre que **no sea una mera paráfrasis** de su implementación, la función hacía más de una cosa (Cap. 3).
- **G31: Conexiones temporales ocultas**: Tres métodos `a()`, `b()`, `c()` que fallan si se llaman en otro orden porque comparten variables de instancia mutables. *Acción*: Crear una tubería explícita (`c(b(a()))`) donde cada paso produce el argumento requerido por el siguiente.
- **G32: Evitar la arbitrariedad**: No crear clases internas, utilitarios sueltos o estructuras caprichosas sin motivo arquitectónico consistente.
- **G33: Encapsular condiciones de límite**: No esparcir `level + 1` o `index - 1` en múltiples líneas; asignarlo una vez a `const nextLevel = level + 1`.
- **G34: Un solo nivel de abstracción por función (SLAP)**: No mezclar en la misma función reglas de negocio de alto nivel (`approveLoan`) con detalles de bajo nivel (`sqlQuery`, concatenación de strings o cabeceras HTTP). Sigue la **Regla Descendente (*Stepdown Rule*)**.
- **G35: Datos configurables en niveles superiores**: Constantes por defecto, rutas, timeouts y umbrales deben vivir arriba en la jerarquía o configuración e inyectarse hacia abajo, nunca esconderse en funciones de nivel profundo.
- **G36: Evitar desplazamientos transitivos (Ley de Demeter)**:
  - Un método de `C` sólo debe invocar métodos de: `C`, objetos creados por él, sus parámetros directos y campos de `C`.
  - **Distinción crítica (Cap. 6 y 11)**: `ctxt.getOptions().getScratchDir().getAbsolutePath()` sobre *Objetos* viola Demeter (usar *Tell, Don't Ask*: `ctxt.createScratchFileStream(name)`). En cambio, encadenar sobre **Estructuras de Datos puras**, **Fluent Builders** o **pipelines funcionales inmutables** (`items.filter(...).map(...)`, `QueryBuilder.select().where().build()`) **NO** viola la Ley de Demeter.

---

## 5. Nombres (`N1–N7` — Cap. 2 y 17)

- **N1: Nombres descriptivos**: Que revelen intención sin requerir leer el cuerpo del método.
- **N2: Nivel correcto de abstracción**: No filtrar detalles de implementación en interfaces (ej. `DayDate` en vez de `SerialDate`; `PhoneNumber` en vez de `phoneString`; evitar `accountList` si no es estrictamente una lista).
- **N3: Nomenclatura estándar**: Usar vocabulario reconocido de patrones (`Factory`, `Adapter`, `Visitor`, `Repository`) para el *dominio de la solución* y el *lenguaje ubicuo* para el *dominio del problema*.
- **N4: Nombres inequívocos**: Distinguir con precisión comportamientos distintos y evitar palabras ruido vacías (`Info`, `Data`, `Object`, `Manager`, `Processor`, `Helper`).
- **N5: Longitud proporcional al ámbito**: Variables `i`, `j` aceptables en un bucle de 4 líneas; nombres descriptivos y buscables para campos de clase, argumentos públicos o constantes globales. En funciones, el contrario: ámbito público amplio → nombres concisos y claros (`openFile`); funciones privadas muy específicas → nombres largos y detallados (`openFileAndThrowIfCorrupted`).
- **N6: Evitar codificaciones**: Sin notación húngara (`strName`), sin prefijos de miembro (`m_`, `f_`) y sin prefijo `I` en interfaces (`ShapeFactory` + `ShapeFactoryImp`, salvo que una convención estricta preexistente del equipo en C#/.NET lo exija en todo el repositorio — Cap. 5 Reglas del Equipo).
- **N7: Describir todos los efectos secundarios**: `getOos()` que además crea un `ObjectOutputStream` si no existía debe llamarse `createOrReturnOos()` (o mejor aún, separarse aplicando CQS). Prohibido hacer juegos de palabras (*punning*: no llamar `add` tanto a sumar dos valores como a insertar en una colección).

---

## 6. Pruebas (`T1–T9` — Cap. 9 y 17)

- **T1: Pruebas insuficientes**: Mientras queden ramas condicionales o casos de error no ejercitados, la suite es insuficiente.
- **T2: Usar herramientas de cobertura**: Medir cobertura de líneas y ramas para hallar huecos rápidamente.
- **T3: No ignorar pruebas triviales**: Documentan contratos básicos con costo mínimo.
- **T4: Prueba ignorada = ambigüedad de requisito**: Sólo usar `@Ignore` / `skip` temporalmente para señalar un requerimiento pendiente de aclaración, nunca para esconder regresiones (`G4`).
- **T5: Probar condiciones de límite**: Probar sistemáticamente bordes numéricos, vacíos, desbordamientos y transiciones.
- **T6: Probar exhaustivamente cerca de los bugs**: Los defectos tienden a agruparse (*clustering*); si hallas un bug en una función, audita y prueba exhaustivamente toda esa función y sus vecinas.
- **T7: Los patrones de fallo revelan diagnósticos**: Tests limpios, granulares y simétricos permiten deducir el fallo mirando qué combinación falló.
- **T8: Los patrones de cobertura revelan causas**: Al depurar, mirar qué líneas no se ejecutan suele señalar el camino roto.
- **T9: Las pruebas deben ser rápidas (F.I.R.S.T.)**: Desacoplar tests unitarios de red, disco lento o bases de datos pesadas usando dobles limpios (*Fakes*, *Stubs*, *In-Memory Adapters*).

---

## 7. Lenguajes Tipados / Imports y Constantes (`J1–J3` — Cap. 17 Modernizado)

- **J1: Higiene en listas de importación**:
  - *Contexto del libro*: En Java de 2008, Uncle Bob sugería colapsar listas de 80+ imports con `import pkg.*;`.
  - **Regla profesional moderna**: **NUNCA** introduzcas `from module import *` en Python (viola PEP 8 y contamina el namespace) ni `import *` indiscriminado en JS/TS. Respeta siempre el linter/configuración del proyecto; si un archivo acumula decenas de imports de dominios dispares, trátalo como síntoma de violación de **SRP** o **exceso de acoplamiento** en esa clase.
- **J2: No heredar constantes**: Jamás implementar una interfaz o heredar una clase base sólo para acceder a sus constantes; usar importación directa del módulo/clase de constantes.
- **J3: Constantes frente a Enumeraciones ricas**: Sustituir enteros o strings sueltos (`status = 1`) por `enum` fuertemente tipados (con métodos y comportamiento asociado cuando aplique) o tipos unión literales estrictos.

---

## 8. Olores Arquitectónicos Adicionales del Libro (Cap. 6, 7, 8, 11 y 13)

- **OA1 — Clases Híbridas (Cap. 6)**: Clases con lógica de negocio que a la vez exponen todos sus campos mediante getters/setters públicos mutables. *Acción*: Decidir si es un **Objeto** (ocultar estado, exponer operaciones de dominio) o una **Estructura de Datos / DTO** (datos puros inmutables sin reglas de negocio).
- **OA2 — Abuso de Active Record (Cap. 6)**: Meter reglas complejas de negocio dentro de entidades ORM/Active Record. *Acción*: Tratar el Active Record como estructura de datos de persistencia y mover la lógica de negocio a objetos de dominio limpios.
- **OA3 — Retorno o Paso de `null` y Excepciones sin envolver (Cap. 7)**: Retornar `null` obliga a plagar el sistema de `if (x != null)`. Lanzar excepciones crudas de terceros acopla a todos los llamadores. *Acción*: Retornar colecciones vacías, *Special Case / Null Object* o `Option`/`Result`; envolver SDKs externos en un *Wrapper* (`LocalPort`) que traduzca todas sus excepciones al dominio del invocador; evitar *Checked Exceptions* y `Error` enums globales (*dependency magnets*).
- **OA4 — Fronteras Desprotegidas (Cap. 8)**: Pasar `Map<String, Object>` genéricos o tipos crudos de librerías externas por toda la aplicación. *Acción*: Encapsular dentro de una clase frontera propia (`Sensors`) y protegerla con *Learning Tests*.
- **OA5 — Mezcla de Construcción y Uso (Cap. 11)**: Esparcir `new ConcreteService()` o bloques `if (service == null) service = new ...` (*lazy init* acoplado) dentro de métodos de negocio, impidiendo testear e incumpliendo SRP/DIP. *Acción*: Mover la construcción a `main`, módulo de composición (*Composition Root*), *Abstract Factory* o Inyección de Dependencias.
- **OA6 — Olores de Concurrencia y Asincronía (Cap. 13 y Apéndice A)**:
  - Mezclar coordinación de hilos/locks/colas con reglas de negocio (viola SRP).
  - Estado mutable compartido sin encapsular o con múltiples métodos `synchronized`/bloqueados interdependientes en el mismo objeto.
  - Secciones críticas grandes que incluyen operaciones lentas o I/O bajo un lock.
  - Posibilidad de *Deadlock* por adquirir múltiples recursos sin orden global consistente.
  - Promesas/tareas lanzadas "al vacío" (*fire-and-forget* sin manejo de error ni cancelación/*graceful shutdown*).
  - Ignorar fallos esporádicos en tests ("pasó al reintentar") en vez de investigarlos como condiciones de carrera.
