---
name: clean-code-standards
description: >-
  Guía integral de autoría y arquitectura para escribir código nuevo con estándares profesionales de
  "Clean Code" (Robert C. Martin / Uncle Bob) y configurar reglas permanentes en proyectos. Úsala
  cuando el usuario pida implementar nuevas funcionalidades, diseñar clases, APIs, manejo de errores,
  límites o concurrencia, aplicar TDD, o configurar al agente para que todo el código futuro siga
  automáticamente las prácticas de Código Limpio.
---

# Clean Code Standards: Autoría Profesional, Arquitectura y Persistencia

Esta skill instruye al agente para diseñar y escribir código nuevo de nivel profesional aplicando la totalidad de **"Código Limpio" (*Clean Code*)** de Robert C. Martin (*Uncle Bob*, Capítulos 1–17 y Apéndice A), e incluye el mecanismo para activar estas prácticas de forma permanente en cualquier repositorio o entorno global.

> **Relación con la suite**: Esta skill gobierna la **autoría de código nuevo (TDD/Diseño)** y la **configuración persistente del agente**. Cuando debas auditar deuda técnica o refactorizar código legado existente paso a paso, compleméntala con la skill hermana `clean-coder`.

---

## 1. Jerarquía de Decisiones de Diseño (Cap. 5 y 12)

Al escribir código en cualquier proyecto, respeta estrictamente esta prioridad:

1. **Reglas y Herramientas del Equipo (Cap. 5)**: Las convenciones activas del repositorio (`.editorconfig`, Prettier, Ruff/Black, ESLint, Checkstyle, `gofmt`, `rustfmt`, arquitectura existente) prevalecen sobre cualquier preferencia estilística individual.
2. **Las 4 Reglas del Diseño Sencillo de Kent Beck (Cap. 12)**, en orden estricto:
   - **1º Ejecuta todas las pruebas**: Un diseño imposible de verificar automáticamente es un mal diseño.
   - **2º No contiene duplicados (`G5` / DRY)**: Unifica conocimiento duplicado sin acoplar conceptos accidentalmente parecidos.
   - **3º Expresa la intención del programador**: Nombres transparentes, estructura clara y uso de nombres estándar de patrones.
   - **4º Minimiza el número de clases y métodos**: **Freno al dogmatismo**: nunca crees capas vacías, interfaces de un solo uso sin frontera real ni docenas de micro-archivos por puro purismo teórico.

---

## 2. Flujo de Autoría Guiado por Pruebas — TDD (Cap. 9)

Salvo que el usuario pida explícitamente un prototipo descartable, desarrolla nueva lógica siguiendo las **Tres Leyes de TDD**:
1. No escribas código de producción sin antes tener una prueba unitaria que falle.
2. No escribas más código en la prueba del necesario para fallar (no compilar cuenta como fallo).
3. No escribas más código de producción del necesario para pasar la prueba actual; luego refactoriza en verde.

**Estándares de Pruebas Limpias**:
- **F.I.R.S.T.**: *Fast* (milisegundos), *Independent* (sin orden ni estado compartido), *Repeatable* (sin depender de red/entorno externo), *Self-Validating* (pasa/falla sin inspección manual), *Timely*.
- **Patrón Build-Operate-Check** (*Arrange-Act-Assert* / *Given-When-Then*) y **Un único concepto por test**.
- **Testing DSL y Doble Estándar**: Extrae ayudantes/builders expresivos para que los tests lean como especificaciones del dominio; en pruebas puedes sacrificar micro-eficiencia de memoria/CPU a cambio de legibilidad absoluta.

---

## 3. Estándares Completos de Autoría por Dimensión

### A. Nombres con Sentido (Cap. 2, `N1–N7`)
- **Intención y precisión**: Prohibidos nombres desinformativos (`accountList` si es un `Set`) y palabras ruido vacías (`Data`, `Info`, `Object`, `Manager`, `Processor`, `Helper`).
- **Sustantivos vs. Verbos**: Clases/Tipos = sustantivos (`InvoiceCalculator`); Funciones = verbos (`calculateTotal`, `isExpired`). Prefiere **métodos factoría estáticos con nombre** (`Complex.fromRealNumber(x)`) sobre constructores sobrecargados ambiguos.
- **Consistencia y Dominios**: Una sola palabra por concepto abstracto en todo el código (no mezclar `get`/`fetch`/`retrieve`); prohibido el *punning* (`add` para cosas semánticamente distintas). Usa términos técnicos/patrones para el *dominio de la solución* y el lenguaje ubicuo del negocio para el *dominio del problema*.
- **Ámbito y Cero Codificaciones**: Variables cortas solo en alcances minúsculos; identificadores largos y buscables en ámbitos amplios (`N5`). Sin notación húngara ni prefijos `m_` o `I` en interfaces (`ShapeFactory`, salvo regla preexistente del equipo).

### B. Funciones y Estructura Descendente (Cap. 3, `F1–F4`, `G23`, `G30`, `G34`)
- **Pequeñas y de Una Sola Cosa**: Idealmente entre 3 y 15 líneas (<20 máx.), máximo 1–2 niveles de indentación; los cuerpos de `if`/`else`/`while` deben ser idealmente de 1 línea llamando a una función explicativa.
- **SLAP y Regla Descendente (*Stepdown Rule*)**: Todas las líneas de una función deben estar exactamente un nivel de abstracción por debajo de su nombre, ordenando el archivo de arriba abajo (llamador encima del llamado).
- **Argumentos y CQS**: Ideal 0–2 argumentos; >3 exige un *Parameter Object* (`F1`). **Prohibidos los argumentos bandera booleanos (`F3`)** y **los argumentos de salida (`F2`)**. Respeta **Command-Query Separation (CQS)** y cero efectos secundarios ocultos (`N7`).
- **Regla de Un Solo `switch` (`G23`)**: Evita repetir `switch`/`if-else` por tipo; confínalo una única vez dentro de una *Abstract Factory* o punto de creación polimórfica.

### C. Comentarios y Formato de Periódico (Cap. 4 y 5, `C1–C5`)
- **Código autoexplicativo**: Antes de escribir un comentario, extrae una variable (`G19`) o función (`G28`) cuyo nombre diga lo mismo.
- **Comentarios permitidos**: Licencias legales, explicación de *intención* arquitectónica, *advertencia de consecuencias* (ej. no thread-safe, costo O(n²)), clarificación de APIs externas opacas y documentación de APIs públicas.
- **Comentarios prohibidos**: Código comentado (`C5`), redundantes (`C3`), historiales/autores (`C1`), cierres `} // end` y separadores visuales.
- **Metáfora del Periódico (Cap. 5)**: Archivos cohesivos (~150–300 líneas), conceptos separados por líneas en blanco, líneas estrechamente relacionadas juntas, variables locales declaradas junto a su uso y **cero alineación horizontal artificial en columnas**.

### D. Objetos, Estructuras de Datos y Ley de Demeter (Cap. 6, `G36`)
- **Antisimetría Datos/Objetos**:
  - Usa **Estructuras de Datos / DTOs inmutables** cuando prevés agregar **nuevas funciones/operaciones** sobre los mismos tipos de datos.
  - Usa **Objetos polimórficos** (estado privado + comportamiento expuesto) cuando prevés agregar **nuevos tipos/variantes** sin modificar las funciones existentes.
  - **Prohibidas las clases Híbridas** y meter reglas de negocio dentro de entidades **Active Record**/ORM.
- **Ley de Demeter (*Tell, Don't Ask*)**: No navegues grafos de objetos (`a.getB().getC().doX()`); pide al colaborador directo que ejecute la operación. *(Los pipelines inmutables `.filter().map()` y Fluent Builders sí son válidos).*

### E. Manejo de Errores y Límites Externos (Cap. 7 y 8)
- **Ámbito transaccional**: Empieza diseñando `try-catch-finally` / *context managers* para dejar el estado consistente ante fallos, aislando el `try/catch` en funciones dedicadas que no mezclen reglas de negocio.
- **Excepciones con contexto y Wrappers**: Usa excepciones *unchecked* (o tipos `Result` idiomáticos, ver [language-idioms.md](./references/language-idioms.md)), incluye operación e intención en el mensaje, y **envuelve APIs de terceros en un *Wrapper* propio (`LocalPort`)** que traduzca sus errores a excepciones definidas según las necesidades del invocador.
- **Cero `null`**: **Nunca devuelvas `null` ni pases `null`**. Usa colecciones vacías, *Special Case / Null Object Pattern*, `Option<T>` o lanza excepción de dominio.
- **Límites limpios (Cap. 8)**: No filtres tipos crudos ni `Map` genéricos de terceros en tu API pública; protégelos con **Pruebas de Aprendizaje (*Learning Tests*)** y usa **Interfaces Deseadas + Adapter** para subsistemas aún no construidos.

### F. Clases, Sistemas y Concurrencia (Cap. 10, 11 y 13)
- **Clases Cohesivas y SOLID (Cap. 10)**: Una sola razón para cambiar (**SRP**, describible en ≤25 palabras sin *"y"*/*"pero"*), abiertas a extensión (**OCP**), interfaces estrechas (**ISP**) y dependientes de abstracciones (**DIP**). Si un subconjunto de métodos opera solo sobre un subconjunto de campos, extrae una nueva clase.
- **Sistemas Limpios (Cap. 11)**: **Separa la construcción del sistema de su uso**. Centraliza la creación en `main` / *Composition Root*, Factorías o Inyección de Dependencias; nunca acoples lógica de dominio a singletons mutables, *lazy init* ad-hoc ni detalles invasivos de frameworks.
- **Concurrencia y Asincronía (Cap. 13 y Apéndice A)**:
  1. Separa estrictamente la coordinación concurrente/async de la lógica de negocio pura (SRP).
  2. Encapsula y reduce al mínimo el estado compartido; prefiere **inmutabilidad, copias de datos y paso de mensajes**.
  3. Mantén las secciones críticas diminutas (cero I/O bloqueante dentro de un lock) y prefiere *Server-Based Locking*.
  4. Prevén *Deadlocks* imponiendo orden global de locks o evitando locks anidados, maneja siempre errores/cancelación en tareas asíncronas y planifica el **cierre ordenado (*graceful shutdown*)** desde el inicio.

---

## 4. Configuración Persistente para Todo Código Futuro

Una *Skill* se carga bajo demanda; para garantizar que el agente aplique automáticamente *Clean Code* en **todos los turnos y conversaciones futuras** sin recordárselo:

1. **Instalación automatizada (Recomendado)**:
   Ejecuta el instalador incluido pasando el directorio del proyecto destino:
   ```bash
   python "<ruta_a_clean-code-standards>/scripts/install_rules.py" "<ruta_del_proyecto>"
   ```
   - Por defecto crea o actualiza de forma segura `AGENTS.md` en la raíz del proyecto (si ya existe un `AGENTS.md` del usuario, inserta o actualiza únicamente la sección delimitada de Clean Code sin borrar sus reglas previas).
   - Opciones soportadas: `--format gemini` (`GEMINI.md`), `--format modular` (`.agents/rules/clean-code.md`) o `--global` (instala en `~/.gemini/config/AGENTS.md` para todos los proyectos del usuario en Antigravity).
2. **Instalación manual**:
   Copia el contenido de [resources/AGENTS.md](./resources/AGENTS.md) a `AGENTS.md`, `GEMINI.md` o `.agents/rules/clean-code.md` en el repositorio.

---

## 5. Referencias y Recursos

- [tdd-and-design-principles.md](./references/tdd-and-design-principles.md): Compendio profundo de arquitectura, SOLID, Antisimetría, Límites, Sistemas y Concurrencia (Cap. 1–13 y Apéndice A).
- [language-idioms.md](./references/language-idioms.md): Adaptación idiomática moderna de Clean Code para **TypeScript/JS, Python, Java/C#, Go y Rust**.
- [clean-code-checklist.md](./references/clean-code-checklist.md): Lista de verificación integral pre-entrega de 10 puntos.
- [resources/AGENTS.md](./resources/AGENTS.md): Fuente única de verdad de la regla persistente lista para proyectos o entorno global.
- [scripts/install_rules.py](./scripts/install_rules.py): Utilidad idempotente para instalar o actualizar la regla sin sobrescribir configuraciones existentes.
