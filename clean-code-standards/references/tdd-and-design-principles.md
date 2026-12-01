# Arquitectura, TDD, Límites, Sistemas y Concurrencia en Clean Code

Compendio técnico exhaustivo de los principios de ingeniería expuestos por Robert C. Martin en **"Código Limpio"** (Capítulos 1–13 y Apéndice A).

---

## 1. Nombres, Formato de Periódico y Comentarios (Cap. 2, 4 y 5)

### Estrategia Avanzada de Nombres (Cap. 2)
- **Dominio de la Solución vs. Dominio del Problema**: Usa nombres técnicos de ciencias de la computación (`JobQueue`, `AccountVisitor`, `RetryPolicy`) para mecanismos algorítmicos o arquitectónicos —los programadores los entienden al instante— y reserva el vocabulario del negocio (*Lenguaje Ubicuo*) para los conceptos que carecen de equivalente técnico puro.
- **Factorías Estáticas sobre Constructores Sobrecargados**: `Complex.fromRealNumber(23.0)` comunica mucho más que `new Complex(23.0)` y permite restringir constructores privados.
- **Contexto con Sentido vs. Contexto Gratuito**: Agrupa variables `addrFirstName`, `addrState` dentro de una clase `Address`, pero nunca agregues un prefijo de aplicación de 3 letras (`GSDAccountAddress`) a todas las clases del proyecto.

### La Metáfora del Periódico y Afinidad Vertical (Cap. 5)
Un archivo bien formateado se lee como un artículo periodístico:
1. **Titular** (nombre del archivo/clase claro y suficiente).
2. **Sinopsis** (constantes públicas y métodos públicos de alto nivel arriba).
3. **Detalles en cascada** (cada método privado ubicado inmediatamente debajo de la función que lo invoca por primera vez — *Distancia y Orden Vertical*).
- **Apertura vertical**: Separa paquetes, imports, métodos y bloques conceptuales con líneas en blanco.
- **Densidad vertical**: Mantén pegadas las líneas con fuerte afinidad conceptual.
- **Horizontal**: Líneas ≤100–120 caracteres; jamás alinees declaraciones o asignaciones en columnas con espacios artificiales (distrae del tipo/operación real y ensucia los *diffs*).

---

## 2. Objetos vs. Estructuras de Datos y Ley de Demeter (Cap. 6)

### La Antisimetría Fundamental
| Criterio | Objetos (OO) | Estructuras de Datos (Procedimental / Funcional) |
| :--- | :--- | :--- |
| **Estado** | Privado y oculto tras abstracciones (ej. `% de combustible`, no `galones`) | Público o inmutablemente expuesto sin ocultar representación |
| **Comportamiento** | Expone verbos de dominio (`Tell, Don't Ask`) | Cero lógica de negocio (sólo transporte o almacenamiento) |
| **Cuándo elegirlo** | Cuando es probable añadir **nuevos tipos de objetos** sin alterar funciones existentes | Cuando es probable añadir **nuevas funciones/operaciones** sin alterar las estructuras de datos |

- **Anti-patrón Híbrido**: Clases con métodos de negocio que además exponen getters/setters mutables para cada campo privado. Reúnen las desventajas de ambos mundos: son difíciles de extender con nuevas funciones y difíciles de extender con nuevos tipos.
- **Active Record**: Trátalo estrictamente como Estructura de Datos de persistencia; pon las reglas del negocio en clases de dominio separadas que contengan o reciban esos datos.

### Ley de Demeter (Principio del Mínimo Conocimiento)
Un método `f` de `C` sólo puede llamar métodos en: `C`, objetos creados dentro de `f`, argumentos pasados a `f` y campos directos de `C`.
- **Violación**: `const scratchDir = ctxt.getOptions().getScratchDir().getAbsolutePath();` (si son Objetos, estás acoplado a 3 niveles internos).
- **Solución (*Tell, Don't Ask*)**: `const stream = ctxt.createScratchFileStream(classFileName);`
- **No es violación**:Si `ctxt.options.scratchDir.absolutePath` son meras Estructuras de Datos pasivas sin comportamiento, o si es un *Fluent Builder* / tubería funcional inmutable.

---

## 3. Errores Limpios y Fronteras con Terceros (Cap. 7 y 8)

### Diseño de Errores (Cap. 7)
1. **Empezar por `try-catch-finally`**: Define una transacción lógica que garantiza que el programa quede en un estado consistente pase lo que pase en el bloque `try`.
2. **Excepciones *Unchecked***: Las excepciones comprobadas en firmas (`throws` en Java) violan el Principio Abierto/Cerrado (OCP): un cambio en el nivel más bajo obliga a alterar las firmas de todas las capas intermedias rompiendo su encapsulamiento.
3. **Definir excepciones según la necesidad del invocador**: Envuelve cualquier cliente externo (pagos, S3, SMTP, colas) en una clase *Wrapper* delgada que capture todas las excepciones del proveedor y lance una o dos excepciones propias del dominio con contexto rico.
4. **Patrón Caso Especial (*Special Case / Null Object*)**: Sustituye chequeos repetitivos de casos borde o `null` por un subtipo polimórfico que encapsule el comportamiento por defecto.

### Límites / Boundaries (Cap. 8)
- **Encapsular colecciones y tipos externos**: En lugar de devolver o pasar `Map<String, Sensor>` por decenas de servicios (permitiendo que cualquiera llame `.clear()` o haga casts inseguros), envuélvelo en una clase `Sensors` con `getById(String id): Sensor`.
- **Pruebas de Aprendizaje (*Learning Tests*)**: Antes de acoplar código de producción a una librería externa nueva, escribe tests unitarios cortos que verifiquen cómo usamos esa librería. Cuestan cero (igual debías aprender la API) y detectan al instante *breaking changes* cuando actualizas la dependencia.
- **Código que aún no existe**: Diseña hoy la interfaz limpia que *desearías tener* desde el punto de vista de tu dominio, avanza usando un `FakeAdapter` en tus pruebas y conecta el `RealAdapter` cuando el equipo externo o servicio esté listo.

---

## 4. Pruebas Limpias, Clases Cohesivas y Sistemas (Cap. 9, 10, 11 y 12)

### Pruebas como Ciudadanos de Primera Clase (Cap. 9)
- Si los tests son sucios y frágiles, mantenerlos cuesta más que el código de producción y el equipo termina borrándolos, perdiendo toda red de seguridad para refactorizar.
- **Testing DSL**: Construye funciones/builders expresivos (`givenAuthenticatedAdmin()`, `whenSubmittingInvoice()`, `thenBalanceEquals()`) ocultando detalles ruidosos de HTTP, mocks o serialización.
- **Doble Estándar**: En producción optimizamos memoria y latencia; en un test unitario priorizamos claridad instantánea incluso si implica estructuras menos compactas, siempre que el test siga siendo rápido (**F**ast).

### Organización, Cohesión y SOLID en Clases (Cap. 10)
- **Orden estándar de una clase**: 1) Constantes públicas, 2) Variables privadas estáticas, 3) Variables privadas de instancia, 4) Funciones públicas, 5) Utilidades privadas inmediatamente después de quien las llama.
- **Cohesión máxima**: Una clase es altamente cohesiva cuando cada método manipula la mayoría de sus variables de instancia. Cuando extraes funciones pequeñas y descubres que ciertos campos sólo son usados por un subgrupo de métodos, **la clase te está pidiendo dividirse** en clases más pequeñas con **SRP**.
- **SOLID práctico**:
  - **SRP**: Una sola razón (actor/eje de negocio) para cambiar.
  - **OCP**: Extender comportamiento añadiendo nuevas implementaciones en vez de editar condicionales probados.
  - **LSP**: Todo subtipo debe honrar el contrato de su abstracción sin sorpresas ni excepciones inesperadas.
  - **ISP**: Interfaces granulares diseñadas para cada cliente consumidor (`G8`).
  - **DIP**: Módulos de negocio dependen de interfaces propias del dominio, nunca de implementaciones concretas de infraestructura.

### Separar la Construcción de un Sistema de su Uso (Cap. 11)
> *"Los sistemas de software deben separar el proceso de inicio —cuando se construyen los objetos de aplicación y se conectan las dependencias— de la lógica de ejecución posterior."* (Cap. 11)

- **Evita la inicialización perezosa acoplada**: Meter `if (repo == null) repo = new MySqlRepo(...)` dentro de servicios de negocio mezcla construcción con ejecución, acopla a detalles concretos y dificulta testear.
- **Tres mecanismos limpios**:
  1. **Separación en `main` / *Composition Root***: `main` construye el grafo completo de dependencias y entrega objetos ya ensamblados a la aplicación, que desconoce cómo fueron creados.
  2. **Factorías Abstractas (*Abstract Factories*)**: Cuando la aplicación necesita decidir *cuándo* crear instancias dinámicas (ej. un `LineItem` por pedido), invoca una interfaz factoría cuya implementación reside en la capa de construcción.
  3. **Inyección de Dependencias (DI / IoC)**: Los objetos declaran sus dependencias por constructor o setter sin instanciarlas jamás por sí mismos.

---

## 5. Concurrencia y Programación Asíncrona (Cap. 13 y Apéndice A)

### Mitos que Debes Descartar
- *"La concurrencia siempre mejora el rendimiento"*: Falso; sólo ayuda cuando hay tiempos de espera (I/O) compartibles o múltiples núcleos aprovechables, e introduce sobrecarga y complejidad severa.
- *"El diseño no cambia al escribir código concurrente"*: Falso; separar **qué** se hace de **cuándo** se hace transforma radicalmente la arquitectura.

### Principios de Defensa contra Errores de Concurrencia
1. **SRP Concurrente**: Mantén el código de gestión de hilos/workers/locks/colas completamente separado de la lógica de dominio no concurrente.
2. **Encapsular severamente los datos**: Limita al extremo el acceso a cualquier dato compartido que pueda mutarse.
3. **Usar copias de datos / Inmutabilidad**: Evita bloquear siempre que puedas copiando objetos en lectura o construyendo resultados nuevos en hilos independientes para consolidarlos al final en un único hilo seguro.
4. **Hilos tan independientes como sea posible**: Que cada worker/request procese datos locales sin compartir estado con otros.
5. **Conocer tu biblioteca estándar**: Usa colecciones *thread-safe* (`ConcurrentHashMap`, canales tipados, `Queue` seguras), tipos atómicos (`AtomicInteger` / CAS) y *Executors* / pools de trabajadores en lugar de hilos crudos o locks manuales propensos a errores.
6. **Bloqueo Basado en el Servidor (*Server-Based Locking*)**: Evita que múltiples clientes coordinen locks externos sobre un recurso; encapsula la sincronización dentro del servidor o en un *Adapter* thread-safe (minimiza duplicación, reduce bugs y tiene un único punto de política).
7. **Secciones críticas mínimas**: Bloquea únicamente las líneas exactas de mutación compartida; jamás llames servicios externos ni operaciones largas con un lock retenido.

### Modelos Clásicos y Prevención de *Deadlock* (Apéndice A)
Domina los 3 problemas base (**Productor-Consumidor**, **Lectores-Escritores**, **Cena de los Filósofos**) y recuerda que un **Deadlock (abrazo mortal)** sólo ocurre si se cumplen simultáneamente **las 4 condiciones de Coffman** (romper cualquiera de las 4 hace imposible el deadlock):
1. *Exclusión mutua* → usar recursos no exclusivos o estructuras *lock-free*/atómicas.
2. *Bloquear y esperar (Lock & Wait)* → verificar todos los recursos antes de retener alguno, liberando si falta uno.
3. *Sin apropiación (No Preemption)* → permitir timeouts que liberen los recursos adquiridos y reintenten.
4. *Espera circular* → imponer un **orden global estricto** en el que todos los participantes adquieren locks.

### Cierre Ordenado y Pruebas de Código Concurrente
- **Planificar el cierre limpio (*Graceful Shutdown*) temprano**: Diseñar señales de cancelación, vaciado de colas (*poison pills* / `AbortSignal` / `context.Context`) antes de que los hilos/tareas tengan dependencias cruzadas.
- **Probar concurrencia con rigor**:
  - **Nunca ignores un fallo intermitente** descartándolo como "error aleatorio de CI": trátalo siempre como condición de carrera hasta demostrar lo contrario.
  - Haz funcionar y prueba el código secuencial (POJOs) al 100% antes de conectarlo al ejecutor concurrente.
  - Haz la concurrencia parametrizable y enchufable (*pluggable*): corre pruebas con más hilos/tareas que núcleos disponibles para forzar cambios de contexto e instrumenta puntos críticos durante tests de estrés.
