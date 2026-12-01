---
name: clean-coder
description: >-
  Audita, revisa y refactoriza bases de código existentes siguiendo los principios y heurísticas de
  "Clean Code" de Robert C. Martin (Uncle Bob). Úsala cuando el usuario solicite revisar un proyecto,
  limpiar deuda técnica, refactorizar funciones o clases complejas, eliminar malos olores (code smells)
  o aplicar la Regla del Boy Scout de forma segura e incremental.
---

# Clean Coder: Auditoría y Refactorización Limpia

Esta skill proporciona un protocolo estructurado y disciplinado para auditar proyectos de software existentes y transformarlos en código limpio, legible, testeable y mantenible, fundamentado estrictamente en las enseñanzas de **"Código Limpio: Manual de estilo para el desarrollo ágil de software"** de Robert C. Martin (*Uncle Bob*).

> **Ley de LeBlanc**: *"Después es igual a nunca" (Later equals never).*  
> **Regla del Boy Scout**: *"Deja el campamento más limpio de lo que lo encontraste."*

---

## Flujo de Trabajo Metódico (5 Fases)

Para refactorizar un proyecto existente sin introducir regresiones ni corromper el diseño, el agente debe seguir obligatoriamente este flujo secuencial:

```
[1. Diagnóstico e Inventario] 
           ↓
[2. Arnés de Pruebas (Red de Seguridad)] 
           ↓
[3. Plan de Refinamiento Sucesivo] 
           ↓
[4. Refactorización Incremental (Baby Steps)] 
           ↓
[5. Verificación y Limpieza Final]
```

---

### Fase 1: Diagnóstico e Inventario de Olores (Code Smells)

1. **Explorar el proyecto y mapear su estructura**:
   - Identificar los puntos críticos: clases "Dios", funciones monstruo, módulos con lógica mezclada y sin pruebas.
   - Opcional: Ejecutar el script auxiliar de detección estática:
     ```bash
     python scripts/scan_smells.py <directorio_del_proyecto>
     ```
2. **Catalogar los olores encontrados utilizando las Heurísticas de Clean Code**:
   - Consultar la referencia completa en [heuristics-and-smells.md](./references/heuristics-and-smells.md).
   - Identificar violaciones en categorías clave:
     - **Nombres**: Nombres crípticos, tipos codificados, prefijos redundantes (`N1-N7`).
     - **Funciones**: Más de 20 líneas, múltiples niveles de abstracción, argumentos booleanos/flags, efectos secundarios (`F1-F4`, `G30`, `G34`).
     - **Comentarios**: Código comentado (`C5`), comentarios redundantes (`C3`) o desfasados (`C2`).
     - **Diseño**: Clases con múltiples responsabilidades (`SRP`), cadenas de llamadas de tren (`G36` / Demeter), retorno o paso de `null`.
3. **Presentar un diagnóstico conciso** al usuario antes de modificar código crítico, priorizando los cambios de mayor impacto.

---

### Fase 2: Construir el Arnés de Pruebas (Red de Seguridad)

> *"El código, sin pruebas, no es limpio. Independientemente de su elegancia, legibilidad y accesibilidad, si no tiene pruebas, no será limpio."* — Michael Feathers / Robert C. Martin (Cap. 1 y 9)

**Regla de oro**: **NUNCA** refactorizar código de producción que no cuente con pruebas unitarias automatizadas que garanticen su comportamiento actual.

1. **Evaluar la cobertura existente**:
   - Comprobar si existen pruebas y si cubren los casos normales y condiciones de límite (`T1`, `T5`).
2. **Si las pruebas no existen o son insuficientes**:
   - Escribir pruebas unitarias de caracterización (pruebas que bloquean el comportamiento actual antes de modificarlo).
   - Asegurarse de que las pruebas sigan las reglas **F.I.R.S.T.** (Fast, Independent, Repeatable, Self-validating, Timely).
   - Ejecutar la suite y verificar que todo esté en verde (100% pasando).

---

### Fase 3: Plan de Refinamiento Sucesivo

Inspirado en el caso de estudio de `Args` (Capítulo 14) y `SerialDate` (Capítulo 16):

1. **No intentar una reescritura masiva "Big Bang"**:
   - Las reescrituras desde cero son trampas comunes que suelen fracasar o tardar meses/años.
2. **Dividir la refactorización en micro-transformaciones**:
   - Cada transformación debe poder compilarse y validarse contra las pruebas en menos de 1-2 minutos.
3. **Definir el orden topológico de trabajo**:
   - Primero: Nombres y eliminación de código comentado o muerto (`G9`, `C5`).
   - Segundo: Extracción de variables explicativas (`G19`) y constantes para números mágicos (`G25`).
   - Tercero: Extracción de funciones pequeñas con un solo nivel de abstracción (`G30`, `G34`).
   - Cuarto: Separación de responsabilidades de clases y encapsulamiento de estructuras (`SRP`, `DIP`).
   - Quinto: Reemplazo de cadenas switch/if por polimorfismo (`G23`) y aislamiento de APIs externas.

---

### Fase 4: Refactorización Incremental ("Baby Steps")

Aplicar las 4 reglas del diseño sencillo de Kent Beck (Cap. 12):
1. **Ejecutar todas las pruebas**: Si tras un cambio las pruebas fallan, detenerse y corregir de inmediato antes de avanzar.
2. **Eliminar duplicación (DRY)**: Extraer métodos comunes, aplicar patrones como *Template Method* (`G5`) o *Strategy*.
3. **Expresar la intención del programador**:
   - Nombres claros que cuenten una historia.
   - Regla descendente (The Stepdown Rule): las funciones deben leerse de arriba a abajo como párrafos de periódico (`Capítulo 3 y 5`).
4. **Minimizar clases y métodos**: Mantener el sistema simple y pragmático sin sobreingeniería innecesaria.

#### Patrones de Refactorización Práctica de Clean Code:
- **Extraer bloques `try/catch`**: El manejo de errores es una única responsabilidad. Una función que maneja errores no debe contener lógica de negocio (Cap. 3 y 7).
- **Separación de Comando y Consulta (CQS)**: Si una función muta estado, no debe retornar datos; si consulta datos, no debe mutar estado.
- **Erradicar `null`**: Sustituir retornos de `null` por objetos de Caso Especial (*Special Case Pattern / Null Object*) o colecciones vacías inmutables (Cap. 7).
- **Romper Choques de Trenes (Ley de Demeter)**: Reemplazar `a.getB().getC().action()` por una delegación adecuada en `a` (`a.doAction()`) o inyección directa.
- **Ocultar dependencias externas**: Envolver librerías de terceros detrás de adaptadores o interfaces propias de la aplicación (Cap. 8).

---

### Fase 5: Verificación y Limpieza Final

1. **Ejecución total de la suite de pruebas**:
   - Confirmar que todos los tests pasan con cero fallos.
2. **Auditoría de comentarios y código muerto**:
   - Borrar todo el código comentado (`C5`). No dejarlo por si acaso: el sistema de control de versiones (Git) lo recordará.
   - Eliminar comentarios redundantes que sólo repiten lo que dice el código (`C3`).
   - Mantener únicamente comentarios legales o que expliquen decisiones técnicas sutiles de diseño (`Cap. 4`).
3. **Revisión de formato**:
   - Archivos legibles, líneas de longitud razonable (máx. 100-120 caracteres), separación visual entre conceptos y variables declaradas cerca de su uso (`Cap. 5`).
4. **Resumen de mejoras para el usuario**:
   - Listar qué olores fueron eliminados, qué clases y funciones fueron extraídas, y cómo mejoró la cohesión y la cobertura de pruebas.

---

## Recursos y Documentación de Referencia

- [heuristics-and-smells.md](./references/heuristics-and-smells.md): Catálogo exhaustivo de síntomas y heurísticas del libro (C1-C5, F1-F4, G1-G36, J1-J3, N1-N7, T1-T9).
- [refactoring-playbook.md](./references/refactoring-playbook.md): Guía detallada con ejemplos prácticos tomados del libro (`Args`, `JUnit`, `SerialDate`).
- [scan_smells.py](./scripts/scan_smells.py): Utilidad de análisis estático rápido para detectar funciones largas, anidamiento excesivo y código comentado.
