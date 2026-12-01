# Catálogo de Síntomas y Heurísticas de Clean Code

Este catálogo recopila la lista completa de heurísticas y olores de código (*code smells*) presentados por Robert C. Martin (*Uncle Bob*) en el Capítulo 17 de **"Código Limpio"**. Utiliza estos códigos como guía y justificación al auditar o refactorizar código.

---

## 1. Comentarios (C)

- **C1: Información inapropiada**  
  Los comentarios no deben almacenar información que pertenece a otros sistemas (control de versiones, historial de cambios, autores, tickets, fechas de modificación). Deben reservarse únicamente para notas técnicas sobre el código y diseño.
- **C2: Comentario obsoleto**  
  Un comentario anticuado o incorrecto desinforma y confunde. Si detectas un comentario desfasado, actualízalo o elimínalo de inmediato.
- **C3: Comentario redundante**  
  Un comentario es redundante si repite lo que el código ya dice con total claridad (ej. `i++; // incrementar i` o Javadocs tipo `@param name el nombre`).
- **C4: Comentario mal escrito**  
  Si un comentario debe escribirse, debe ser breve, gramaticalmente correcto, conciso y preciso.
- **C5: Código comentado**  
  **Nunca dejes código comentado en producción.** Se estanca, desactualiza y confunde. El sistema de control de versiones (Git) conserva el historial. Bórralo sin piedad.

---

## 2. Entorno (E)

- **E1: La generación del proyecto requiere más de un paso**  
  El build o construcción del proyecto debe poder realizarse con un único comando simple (ej. `npm run build`, `mvn clean install`, `cargo build`).
- **E2: Las pruebas requieren más de un paso**  
  Toda la suite de pruebas debe ejecutarse con una sola acción o comando (`pytest`, `npm test`, botón de IDE).

---

## 3. Funciones (F)

- **F1: Demasiados argumentos**  
  Las funciones deben tener pocos argumentos: lo ideal es 0 (niládico), luego 1 (monádico), y luego 2 (diádico). Tres (triádico) requiere justificación, y más de 3 debe evitarse encapsulando en un objeto de parámetros.
- **F2: Argumentos de salida**  
  Los argumentos se esperan como entradas. Evita mutar parámetros pasados por referencia para devolver valores. Cambia el estado del propio objeto (`report.appendFooter()`) o devuelve un valor.
- **F3: Argumentos de indicador (Flag Arguments)**  
  Pasar booleanos a una función indica que hace más de una cosa (hace algo si es `true` y otra cosa si es `false`). Divide la función en dos métodos independientes.
- **F4: Función muerta**  
  Métodos que nunca se invocan deben ser eliminados.

---

## 4. General (G)

- **G1: Varios lenguajes en un archivo de código**  
  Evita mezclar múltiples lenguajes en un solo archivo (mezcla desordenada de HTML, JavaScript, SQL, Java/Python, etc.). Minimiza la cantidad de lenguajes secundarios.
- **G2: Comportamiento evidente no implementado**  
  (Principio de la Mínima Sorpresa). Las funciones deben implementar comportamientos intuitivos que cualquier programador esperaría (ej. si convierte strings a meses, debe soportar mayúsculas, minúsculas y abreviaturas comunes).
- **G3: Comportamiento incorrecto en los límites**  
  No confíes en la intuición: busca siempre los valores extremos, condiciones límite, colecciones vacías, índices `0` y `n-1`, y crea pruebas para cada caso.
- **G4: Medidas de seguridad canceladas**  
  Desactivar advertencias del compilador, omitir validaciones o desactivar pruebas que fallan genera deuda técnica crítica.
- **G5: Duplicación (Principio DRY)**  
  La regla de oro del libro: cada duplicado representa una abstracción fallida. Extrae subrutinas, clases, o utiliza patrones como *Template Method* o *Strategy*.
- **G6: Código en un nivel de abstracción incorrecto**  
  Separa conceptos generales de alto nivel de conceptos de detalle de bajo nivel. La clase base nunca debe conocer detalles específicos de sus subclases ni mezclar niveles de detalle.
- **G7: Clases base que dependen de sus variantes**  
  Las clases base deben ser independientes de sus derivadas; no deben conocer ni referenciar a sus subclases concretas.
- **G8: Exceso de información / Interfaces amplias**  
  Clases con demasiados métodos públicos crean acoplamiento. Diseña interfaces mínimas, concisas y bien encapsuladas. Oculta datos y funciones de soporte.
- **G9: Código muerto**  
  Elimina ramas `if/else` imposibles de alcanzar, bloques `catch` que nunca saltan, y utilidades huérfanas.
- **G10: Separación vertical**  
  Define variables y funciones cerca de donde se usan. Variables locales justo encima de su uso; métodos privados justo debajo de la función que los invoca.
- **G11: Incoherencia**  
  Usa convenciones consistentes. Si para una tarea usas el término `processRequest`, no uses en otra `handleTask` para lo mismo.
- **G12: Desorden**  
  Constructores vacíos sin sentido, imports sin uso, variables sobrantes y comentarios vacíos deben eliminarse.
- **G13: Conexiones artificiales**  
  No ubiques elementos en lugares ajenos solo por conveniencia temporal (ej. enums genéricos dentro de clases específicas).
- **G14: Envidia de las características (Feature Envy)**  
  Un método de una clase no debe manipular intensamente los campos y getters de otra clase. El método debe pertenecer a la clase cuyos datos manipula.
- **G15: Argumentos de selector**  
  No uses booleanos o enums pasados a un método para elegir qué camino seguir; divide en funciones especializadas.
- **G16: Intención desconocida**  
  Evita código críptico, expresiones matemáticas condensadas ininteligibles o notaciones oscuras. Dedica tiempo a hacer evidente la intención.
- **G17: Responsabilidad desubicada**  
  Ubica cada función o constante donde el lector espere encontrarla, no donde te sea más fácil programarla.
- **G18: Elementos estáticos incorrectos**  
  No uses métodos estáticos si existe la posibilidad de que el comportamiento requiera polimorfismo en el futuro.
- **G19: Usar variables explicativas**  
  Divide cálculos intermedios o expresiones complejas en variables intermedias con nombres altamente descriptivos.
- **G20: Nombres de función que describan lo que hacen**  
  El nombre de una función debe reflejar con exactitud lo que ejecuta, incluyendo mutaciones o efectos secundarios (`createOrReturn...`).
- **G21: Comprender el algoritmo**  
  No te conformes con que el código "medio funcione" tras prueba y error. Refactorízalo hasta que su lógica y algoritmo sean cristalinos.
- **G22: Convertir dependencias lógicas en físicas**  
  Si un módulo asume una constante o comportamiento de otro, no lo asumas implícitamente: expónlo explícitamente a través de métodos o interfaces.
- **G23: Polimorfismo antes que If/Else o Switch/Case**  
  Reemplaza cadenas `switch` o `if/else` repetidas basadas en tipos por clases derivadas y polimorfismo. Tolera `switch` únicamente si está encapsulado dentro de una fábrica abstracta.
- **G24: Seguir las convenciones estándar**  
  Aplica el estándar común de codificación del equipo y del lenguaje.
- **G25: Sustituir números mágicos por constantes con nombre**  
  Oculta literales numéricos o cadenas arbitrarias tras constantes descriptivas (ej. `SECONDS_PER_DAY = 86400`).
- **G26: Precisión**  
  Toma decisiones precisas: comprueba `null`, usa tipos monetarios apropiados (enteros/cents o BigDecimal), maneja concurrencia y transacciones explícitamente.
- **G27: Estructura sobre convención**  
  Prefiere restricciones estructurales del lenguaje (clases abstractas, interfaces, tipos) sobre meras convenciones de nomenclatura.
- **G28: Encapsular condicionales**  
  Extrae condiciones booleanas complejas a métodos descriptivos (`if (shouldBeDeleted(timer))` en lugar de `if (timer.hasExpired() && !timer.isRecurrent())`).
- **G29: Evitar condicionales negativas**  
  Expresa siempre condiciones en positivo (`if (buffer.shouldCompact())` es superior a `if (!buffer.shouldNotCompact())`).
- **G30: Las funciones sólo deben hacer una cosa**  
  Aplica el Principio de Responsabilidad Única a nivel de función. Si una función hace varias tareas, divídela.
- **G31: Conexiones temporales ocultas**  
  Si la función A debe llamarse antes de la función B, haz que la firma de B reciba el resultado de A para forzar el orden cronológico físicamente.
- **G32: Evitar la arbitrariedad**  
  Todo elemento de diseño debe tener una razón bien fundamentada y perceptible por el lector.
- **G33: Encapsular condiciones de límite**  
  No disemines `+1` o `-1` en tu código; encapsula la frontera en una variable descriptiva como `nextLevel = level + 1`.
- **G34: Las funciones sólo deben descender un nivel de abstracción (SLAP)**  
  Todas las instrucciones dentro de una función deben pertenecer exactamente al mismo nivel de abstracción, un nivel por debajo del nombre de la función.
- **G35: Mantener los datos configurables en los niveles superiores**  
  Constantes de configuración y valores por defecto deben residir en niveles superiores y pasarse hacia abajo, nunca enterrarse en funciones profundas.
- **G36: Evitar desplazamientos transitivos (Ley de Demeter / No a los Choques de Trenes)**  
  Evita cadenas de navegación como `a.getB().getC().action()`. Los módulos sólo deben hablar con sus colaboradores directos ("habla con tus amigos, no con desconocidos").

---

## 5. Nombres (N)

- **N1: Elegir nombres descriptivos**  
  El 90% de la legibilidad depende de los nombres. Dedica tiempo a elegirlos y modifícalos cuando descubras una mejor alternativa.
- **N2: Elegir nombres en el nivel correcto de abstracción**  
  No nombres reflejando la implementación (`SerialDate`), sino la abstracción que representa (`DayDate`).
- **N3: Usar nomenclatura estándar siempre que sea posible**  
  Usa nombres de patrones de diseño reconocidos (`Factory`, `Adapter`, `Decorator`) y convenciones del ecosistema.
- **N4: Nombres inequívocos**  
  Evita ambigüedad en lo que una función hace (`renamePageAndOptionallyAllReferences` es mejor que `doRename`).
- **N5: Usar nombres extensos para ámbitos extensos**  
  El tamaño de un nombre debe corresponderse con el tamaño de su ámbito: variables de una letra solo en métodos de pocas líneas; variables globales o de amplio alcance deben ser largas y buscables.
- **N6: Evitar codificaciones**  
  Elimina prefijos como `m_`, `f_`, notación húngara y prefijos de interfaz como `I` (ej. usa `ShapeFactory`, no `IShapeFactory`).
- **N7: Los nombres deben describir efectos secundarios**  
  Si un método obtiene algo pero además lo crea si no existe, su nombre debe decirlo (`getOrCreate...`).

---

## 6. Pruebas (T)

- **T1: Pruebas insuficientes**  
  Una suite debe probar todo lo que potencialmente pueda fallar.
- **T2: Usar herramientas de cobertura**  
  Utiliza herramientas de análisis de cobertura para detectar ramas e instrucciones no comprobadas.
- **T3: No ignorar pruebas triviales**  
  Son sencillas de escribir y aportan valor documental.
- **T4: Una prueba ignorada es una pregunta sobre una ambigüedad**  
  Usa pruebas con `@Ignore` o pruebas comentadas temporales para documentar dudas de requerimientos.
- **T5: Probar condiciones de límite**  
  Los fallos se concentran en los extremos: prueba siempre los límites.
- **T6: Probar de forma exhaustiva junto a los errores**  
  Los errores suelen congregarse: donde encuentres un fallo, agrega pruebas intensivas.
- **T7: Los patrones de fallo son reveladores**  
  Observa qué pruebas fallan en conjunto para diagnosticar la causa raíz.
- **T8: Los patrones de cobertura son reveladores**  
  El código que no se ejecuta al pasar las pruebas suele contener los bugs latentes.
- **T9: Las pruebas deben ser rápidas**  
  Una suite lenta no se ejecuta periódicamente. Mantén las pruebas rápidas para fomentar su ejecución continua.

---

## 7. Java y Lenguajes Orientados a Objetos (J)

- **J1: Evitar listas extensas de importación mediante comodines**  
  Si usas dos o más clases de un paquete, prefiere `import package.*;` para desaturar la cabecera.
- **J2: No heredar constantes**  
  No implementes interfaces solo para heredar constantes; usa imports estáticos (`import static ...`).
- **J3: Constantes frente a enumeraciones**  
  Usa `enum` en lugar de constantes numéricas `public static final int`. Los enums aportan tipos fuertes, métodos y legibilidad.
