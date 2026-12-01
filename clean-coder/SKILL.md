---
name: clean-coder
description: >-
  Audita calidad de código, diagnostica deuda técnica y refactoriza código existente de forma
  incremental y segura aplicando la totalidad de "Clean Code" de Robert C. Martin (Uncle Bob).
  Úsala cuando el usuario pida revisar o calificar un repositorio, detectar code smells, limpiar
  funciones o clases complejas, agregar pruebas de caracterización, sanear manejo de errores,
  límites o concurrencia, o aplicar la Regla del Boy Scout.
---

# Clean Coder: Auditoría Profesional y Refactorización Incremental

Esta skill equipa al agente con un protocolo de ingeniería disciplinado para auditar y transformar bases de código existentes en software limpio, legible, cohesivo y probado, basado íntegramente en **"Código Limpio" (*Clean Code*)** de Robert C. Martin (*Uncle Bob*, Capítulos 1–17 y Apéndice A).

> **Ley de LeBlanc**: *"Después es igual a nunca" (Later equals never).* (Cap. 1)
> **Regla del Boy Scout**: *"Deja siempre el campamento más limpio de lo que lo encontraste."* (Cap. 1)

> **Relación con la suite**: Esta skill gobierna la **auditoría y refactorización de código existente**. Cuando la tarea consista en **diseñar código nuevo desde cero (TDD)** o **configurar reglas permanentes (`AGENTS.md` / `GEMINI.md`)** para todo el código futuro, compleméntala con la skill hermana `clean-code-standards`.

---

## 1. Selección del Modo Operativo

Antes de tocar cualquier archivo, identifica cuál de estos tres modos corresponde a la solicitud del usuario:

| Modo | Cuándo aplicarlo | Alcance permitido |
| :--- | :--- | :--- |
| **Modo A: Auditoría (Solo Lectura)** | El usuario pide *"revisa"*, *"analiza"*, *"evalúa"* o *"busca code smells"* sin pedir cambios directos. | Cero ediciones. Ejecuta el escáner y la inspección semántica, y entrega un informe priorizado citando códigos (`C/E/F/G/J/N/T`) y líneas exactas. |
| **Modo B: Boy Scout (Quirúrgico)** | El usuario pide corregir un bug o tocar un módulo puntual limpiando su entorno inmediato. | Limpia únicamente las funciones/clases tocadas sin alterar firmas públicas externas ni generar *diffs* masivos de formato en código ajeno. |
| **Modo C: Refactorización Profunda** | El usuario pide refactorizar un módulo, clase, servicio o proyecto legado. | Ejecuta obligatoriamente el **Flujo Metódico de 5 Fases** descrito a continuación. |

---

## 2. Flujo Metódico de Refactorización (5 Fases)

```text
[1. Diagnóstico Integral] ──► [2. Costuras y Arnés de Pruebas] ──► [3. Plan Topológico]
                                                                            │
[5. Verificación y Formato del Equipo] ◄── [4. Refinamiento Incremental (Baby Steps)]
```

### Fase 1: Diagnóstico Integral e Inventario de Olores

1. **Ejecutar el escáner estático auxiliar**:
   Ubica la ruta absoluta de `scripts/scan_smells.py` relativa a este archivo `SKILL.md` y ejecútalo sobre el directorio o archivo objetivo:
   ```bash
   python "<ruta_a_clean-coder>/scripts/scan_smells.py" "<ruta_objetivo>"
   ```
   *(Usa `--json` si necesitas procesar numerosos hallazgos programáticamente).*
2. **Realizar inspección semántica profunda** (lo que ningún analizador sintáctico ve por sí solo):
   Consulta [heuristics-and-smells.md](./references/heuristics-and-smells.md) y evalúa las 8 dimensiones del libro:
   - **Nombres (Cap. 2, `N1–N7`)**: Desinformación, ruido (`Info`, `Data`, `Manager`, `Processor`), codificaciones (`m_`, `IShape`), incoherencia léxica (`get`/`fetch`/`retrieve`) o mezcla de dominios.
   - **Funciones (Cap. 3, `F1–F4`, `G30`, `G34`)**: Mezcla de niveles de abstracción (SLAP), violación de la Regla Descendente (*Stepdown*), argumentos bandera (`bool`), efectos secundarios ocultos (`N7`), violación de CQS.
   - **Comentarios y Formato (Cap. 4–5, `C1–C5`, `G10`, `G12`)**: Código comentado, comentarios redundantes/obsoletos, ruptura de la *Metáfora del Periódico* o mala distancia/afinidad vertical.
   - **Objetos, Datos y Demeter (Cap. 6, `G8`, `G14`, `G36`)**: Clases híbridas (mitad objeto, mitad DTO), lógica de negocio metida en *Active Records*, *Feature Envy* y choques de trenes sobre objetos de comportamiento.
   - **Errores y Límites (Cap. 7–8)**: Códigos de error en lugar de excepciones/tipos resultado, `try/catch` mezclados con lógica de negocio, retorno o paso de `null`, APIs o colecciones de terceros expuestas sin *Wrapper*.
   - **Clases y Sistemas (Cap. 10–11, `G6`, `G7`, `G23`)**: Baja cohesión, violación de SRP/OCP/DIP, *switches* repetidos fuera de una *Abstract Factory*, mezcla de **construcción del sistema** (`new`, inicialización perezosa acoplada) con **lógica de uso**.
   - **Concurrencia y Asincronía (Cap. 13)**: Lógica concurrente mezclada con negocio, estado mutable compartido sin encapsular, secciones críticas extensas, riesgo de *deadlock* o ausencia de cierre limpio (*graceful shutdown*).
   - **Pruebas (Cap. 9, `T1–T9`)**: Cobertura inexistente, tests lentos, acoplados, sin estructura *Build-Operate-Check* o sin pruebas de condiciones límite (`G3`, `T5`).
3. **Priorizar por riesgo/impacto**: Si hay cambios arquitectónicos amplios, presenta brevemente el diagnóstico antes de editar.

---

### Fase 2: Costuras de Desacoplamiento (*Seams*) y Arnés de Pruebas

> *"El código sin pruebas no es limpio."* — Robert C. Martin (Cap. 9)

1. **Ejecutar la suite existente** en un solo comando (`E2`) y verificar su estado base.
2. **Si el área a refactorizar carece de pruebas**:
   - **Caso directo**: Escribe **pruebas de caracterización** (y **Pruebas de Aprendizaje / *Learning Tests*** si envuelves librerías externas, Cap. 8) que capturen el comportamiento actual, casos normales y fronteras (`T5`).
   - **Código legado acoplado imposible de instanciar en tests**: Introduce primero una **costura mínima (*seam*)** sin cambiar la lógica (extraer interfaz + inyectar por constructor con valor por defecto compatible, o aislar llamada estática/I/O en un método protegible, ver [refactoring-playbook.md](./references/refactoring-playbook.md)).
3. **Calidad del test**: Aplica **F.I.R.S.T.**, patrón *Build-Operate-Check* y un **DSL de pruebas** expresivo (Cap. 9). Verifica 100% de tests en verde antes de pasar a la Fase 3.

---

### Fase 3: Plan de Refinamiento Sucesivo y Protección de Contratos

Inspirado en los casos de estudio `Args` (Cap. 14), `ComparisonCompactor` (Cap. 15) y `SerialDate` (Cap. 16):

1. **Prohibido el "Big Bang"**: Nunca reescribas un módulo entero de golpe rompiendo la compilación durante decenas de ediciones.
2. **Protección de APIs Públicas (Guardrail crítico)**:
   - Antes de renombrar una función exportada, cambiar el orden de sus parámetros o dividir un *flag argument* (`F3`), **busca todos sus invocadores en el proyecto**.
   - Si forma parte de una API pública consumida externamente (librería, SDK, endpoint REST, contrato compartido), mantén un método fachada/puente delegador (marcado como `@deprecated` si aplica) mientras expones las nuevas funciones limpias.
3. **Orden topológico recomendado (de menor a mayor radio de impacto)**:
   - **Paso 1 (Higiene)**: Eliminar código comentado (`C5`), código muerto (`F4`, `G9`), imports sin uso (`G12`) y comentarios basura (`C1–C3`).
   - **Paso 2 (Claridad local)**: Renombrar variables/métodos privados (`N1–N7`), extraer constantes para números mágicos (`G25`, `G35`), variables explicativas (`G19`) y condiciones de límite (`G33`).
   - **Paso 3 (Funciones y Errores)**: Encapsular condicionales positivas (`G28`, `G29`), extraer funciones de un solo nivel de abstracción (`G30`, `G34`) en orden descendente (*Stepdown*), separar CQS, aislar bloques `try/catch` y erradicar retornos `null` (Cap. 3 y 7).
   - **Paso 4 (Clases y Límites)**: Dividir clases por pérdida de cohesión (`SRP`), eliminar *Feature Envy* (`G14`) y choques de trenes (`G36`), envolver dependencias de terceros tras *Adapters/Wrappers* (Cap. 8).
   - **Paso 5 (Polimorfismo, Sistemas y Concurrencia)**: Sustituir `switch`/mapas paralelos por polimorfismo (`G23`), separar construcción de uso con DI/Factorías (Cap. 11) y aislar secciones concurrentes/asíncronas (Cap. 13).

---

### Fase 4: Ejecución Incremental (*Baby Steps*) y Pragmatismo

Aplica en cada paso las **4 Reglas del Diseño Sencillo de Kent Beck** en orden estricto de prioridad (Cap. 12):
1. **Ejecuta todas las pruebas** (valida tras cada transformación; si algo falla, corrige o revierte ese micro-paso antes de continuar).
2. **No contiene duplicación (`G5` / DRY)** (unifica algoritmos repetidos con extracción de métodos, *Strategy* o *Template Method*).
3. **Expresa la intención del programador** (el código debe leerse como prosa bien redactada).
4. **Minimiza el número de clases y métodos** (**Anti-dogmatismo**: no crees 10 interfaces de una sola implementación ni fragmentes lógica cohesiva en micro-archivos artificiales si no aporta claridad ni desacoplamiento real).

> **Adaptación al lenguaje del proyecto**: Respeta los modismos nativos (ej. en Go `(val, err)` es idiomático frente a excepciones; en Rust/TS `Result`/`Option` sustituyen a `null`; los pipelines `.filter().map()` sobre datos inmutables **no** violan la Ley de Demeter; nunca uses `import *` en Python o JS/TS).

---

### Fase 5: Verificación Final y Reglas del Equipo

1. **Suite completa en verde**: Ejecuta pruebas unitarias, de integración y chequeo de tipos/linter del proyecto (`G4`: prohibido silenciar advertencias o tests fallidos para salir del paso).
2. **Formato y Reglas del Equipo (Cap. 5)**:
   - Si el repositorio tiene formateador configurado (Prettier, Black, Ruff, gofmt, rustfmt, Checkstyle, `.editorconfig`), **las reglas del equipo mandan sobre cualquier preferencia individual**.
   - Verifica la *Metáfora del Periódico*: conceptos de alto nivel arriba, funciones llamadas inmediatamente debajo de su invocador, afinidad vertical clara y sin alineación horizontal artificial en columnas.
3. **Re-ejecutar `scan_smells.py`** para confirmar la reducción verificable de olores.
4. **Entregar resumen ejecutivo**: Detalla qué olores se corrigieron (con sus códigos), qué cobertura de pruebas se añadió y qué decisiones de compatibilidad se respetaron. Si el usuario desea mantener estos estándares de forma automática en adelante, ofrécele instalar la regla persistente mediante `clean-code-standards`.

---

## 3. Referencias y Herramientas de esta Skill

- [heuristics-and-smells.md](./references/heuristics-and-smells.md): Catálogo completo de las 66 heurísticas del Cap. 17 (`C`, `E`, `F`, `G`, `J`, `N`, `T`) más olores arquitectónicos y de concurrencia (Cap. 6, 7, 8, 11 y 13), con notas multi-lenguaje.
- [refactoring-playbook.md](./references/refactoring-playbook.md): Recetario práctico paso a paso (*Seams* para código legado, `ComparisonCompactor`, `Args`, división por cohesión, *Wrappers* de límites, `try/catch` y saneamiento concurrente).
- [scan_smells.py](./scripts/scan_smells.py): Escáner estático multi-lenguaje (AST nativo en Python + analizador léxico limpio para TS/JS/Java/C#/Go/Rust) libre de falsos positivos en comentarios y cadenas fluidas.
