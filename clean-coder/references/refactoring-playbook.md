# Playbook de Refactorización Limpia (Refinamiento Sucesivo)

Este documento detalla la metodología práctica para transformar código sucio en código limpio paso a paso, tal como demuestra Uncle Bob en los capítulos 14 (`Args`), 15 (`ComparisonCompactor`) y 16 (`SerialDate`) de *Clean Code*.

---

## 1. Filosofía del Refinamiento Sucesivo

> *"Para escribir código limpio, primero debe crear código imperfecto y después limpiarlo... El primer borrador puede estar desorganizado, de modo que lo retoca y mejora hasta que se lea de la forma adecuada."* — Robert C. Martin (Cap. 14)

Los programadores inexpertos se detienen tan pronto como el código compila y funciona ("funciona, no lo toques"). Los profesionales saben que ahí es exactamente donde empieza el trabajo de limpieza y diseño.

### Las 3 Reglas del Proceso de Refactorización:
1. **Nunca refactorizar sin pruebas verdes**: Antes de cambiar una sola línea de lógica, debe haber una suite de pruebas que valide el comportamiento actual.
2. **Pasos microscópicos (Baby Steps)**: Modifica una variable o extrae un método a la vez. Ejecuta las pruebas tras cada cambio. Si algo falla, es trivial saber qué lo causó.
3. **Mantener el código funcionando en todo momento**: No dejes el sistema roto entre turnos. Cada micro-paso debe compilar y pasar los tests.

---

## 2. Anatomía de una Refactorización Real: Caso ComparisonCompactor (Cap. 15)

El capítulo 15 ilustra cómo Uncle Bob toma un módulo funcional de JUnit y lo perfecciona siguiendo la Regla del Boy Scout:

### Paso 1: Eliminar prefijos de ámbito innecesarios (`N6`)
- **Antes**: Variables miembro como `fExpected`, `fActual`, `fPrefix`, `fSuffix`.
- **Acción**: Eliminar el prefijo `f` obsoleto (`expected`, `actual`, `prefixIndex`, `suffixIndex`).

### Paso 2: Encapsular condicionales complejas (`G28`) y evitar negativos (`G29`)
- **Antes**:
  ```java
  if (expected == null || actual == null || areStringsEqual())
      return Assert.format(message, expected, actual);
  ```
- **Acción**: Extraer a método explicativo y transformar a condición positiva:
  ```java
  if (canBeCompacted()) {
      // lógica principal
  } else {
      return Assert.format(message, expected, actual);
  }
  
  private boolean canBeCompacted() {
      return expected != null && actual != null && !areStringsEqual();
  }
  ```

### Paso 3: Asignar nombres que no oculten efectos secundarios (`N4`, `N7`)
- La función original `compact` no sólo compactaba, sino que formateaba la salida con aserciones.
- Se renombró a: `formatCompactedComparison`.

### Paso 4: Separación de responsabilidades y niveles de abstracción (`G30`, `G34`)
- La función que formatea (`formatCompactedComparison`) delega la compactación a una función pura (`compactExpectedAndActual`).
- Se descompone la función en párrafos descendentes (The Stepdown Rule): funciones que leen como prosa de arriba a abajo.

### Paso 5: Evitar dependencias temporales ocultas (`G31`)
- Si `findCommonSuffix` necesita que `findCommonPrefix` se haya ejecutado antes, no dejes esa dependencia implícita:
  ```java
  // En lugar de confiar en que alguien llame a ambos en orden:
  private void findCommonPrefixAndSuffix() {
      findCommonPrefix();
      // calcular sufijo...
  }
  ```

### Paso 6: Encapsular condiciones de límite (`G33`)
- Sustituir operaciones crudas como `+ 1` o `- 1` por variables con nombre que expliquen su significado (`suffixLength`, `prefixLength`).

---

## 3. Anatomía de la Migración a Polimorfismo: Caso Args (Cap. 14)

Cuando una clase acumula múltiples mapas de tipos (`booleanArgs`, `stringArgs`, `intArgs`), `switch` de tipos y funciones `set...`:

1. **Crear una interfaz / clase base común**:
   - Se crea `ArgumentMarshaler` con métodos `set(Iterator<String> currentArgument)` y `get()`.
2. **Crear la primera derivación concreta**:
   - `BooleanArgumentMarshaler implements ArgumentMarshaler`.
3. **Sustituir gradualmente el mapa específico por el mapa genérico**:
   - Mantener ambos mapas temporalmente mientras se migra método a método.
   - Ejecutar pruebas en cada sustitución.
4. **Migrar los demás tipos uno por uno**:
   - `StringArgumentMarshaler`, `IntegerArgumentMarshaler`, `DoubleArgumentMarshaler`.
5. **Eliminar el switch de tipos (`G23`)**:
   - El método `setArgument` pasa de tener un bloque `if/else` gigantesco a una sola línea polimórfica:
   ```java
   private void setArgument(char argChar) throws ArgsException {
       ArgumentMarshaler m = marshalers.get(argChar);
       if (m == null) throw new ArgsException(UNEXPECTED_ARGUMENT, argChar);
       m.set(currentArgument);
   }
   ```
6. **Aislar excepciones en su propio módulo (Cap. 7 y 14)**:
   - Extraer `ArgsException` con sus códigos de error a su propio archivo, liberando la clase principal de la responsabilidad de formatear mensajes de error.

---

## 4. Checklist Rápido de Refactorización

Antes de dar por terminada la refactorización de un archivo:
- [ ] ¿El archivo tiene menos de 200-300 líneas? (Cap. 5)
- [ ] ¿Cada función tiene menos de 20 líneas y no más de 1-2 niveles de anidación? (Cap. 3)
- [ ] ¿Cada función hace una sola cosa y está en un único nivel de abstracción? (Cap. 3, G30, G34)
- [ ] ¿Se eliminaron todos los argumentos booleanos/flags en funciones? (Cap. 3, F3, G15)
- [ ] ¿Se eliminaron todos los retornos de `null` sustituyéndolos por colecciones vacías o Caso Especial? (Cap. 7)
- [ ] ¿Se eliminó todo el código comentado? (Cap. 4, C5)
- [ ] ¿Los nombres revelan intención sin prefijos ni desinformación? (Cap. 2, N1-N7)
- [ ] ¿Los bloques try/catch están extraídos en funciones dedicadas? (Cap. 3 y 7)
- [ ] ¿Todas las pruebas unitarias pasan limpiamente sin advertencias? (Cap. 9, T1-T9)
