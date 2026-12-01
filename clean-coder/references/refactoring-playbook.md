# Playbook de Refactorización Limpia (Refinamiento Sucesivo)

Guía operativa con recetas paso a paso para transformar código legado o sucio en código limpio sin romper el sistema, basada en los Capítulos 3, 6, 7, 8, 10, 13, 14 (`Args`), 15 (`ComparisonCompactor`) y 16 (`SerialDate`) de *"Código Limpio"*.

---

## Reglas Inquebrantables de Toda Sesión de Refactorización

1. **Separación de sombreros**: En un mismo micro-paso, **o refactorizas estructura** (manteniendo comportamiento idéntico) **o cambias funcionalidad**, jamás ambos a la vez.
2. **Red verde continua**: Cada transformación debe compilar y pasar todas las pruebas antes de abordar la siguiente.
3. **Respeto a contratos externos**: Si una firma es consumida fuera del módulo y no puedes actualizar todos sus clientes en el mismo cambio, conserva un método puente delegador.

---

## Receta 1: Abrir Costuras (*Seams*) en Código Legado sin Tests (Cap. 8, 9, 10 y 11)

**Síntoma**: Quieres refactorizar una función gigante, pero instancia directamente clientes HTTP, bases de datos, relojes del sistema (`Date.now()`) o singletons estáticos (`OA5`, `G18`).

**Pasos seguros**:
1. **Parametrizar el constructor o método con valor por defecto compatible**:
   ```typescript
   // ANTES: imposible probar sin golpear Stripe ni el reloj real
   export class BillingService {
     chargeMonthly(userId: string) {
       const gateway = new StripeGateway(process.env.STRIPE_KEY!);
       const now = new Date();
       // ... 80 líneas de cálculo y cobro ...
     }
   }

   // COSTURA MÍNIMA (0 cambios para llamadores existentes, 100% testeable)
   export class BillingService {
     constructor(
       private readonly gateway: PaymentGateway = new StripeGateway(process.env.STRIPE_KEY!),
       private readonly clock: Clock = systemClock
     ) {}
   }
   ```
2. Escribir **pruebas de caracterización** inyectando un `FakePaymentGateway` y un `FixedClock` hasta cubrir ramas principales y bordes (`T1`, `T5`).
3. Recién con la suite en verde, descomponer las 80 líneas internas.

---

## Receta 2: Descomposición Descendente (SLAP) + Aislamiento de `try/catch` (Cap. 3 y 7)

**Síntoma**: Una función mezcla validación, manejo de excepciones, llamadas de bajo nivel y reglas de negocio (`G30`, `G34`).

** Principio de Uncle Bob (Cap. 3 y 7)**: *"El manejo de errores es una sola cosa"*. Una función con `try/catch/finally` debe empezar en `try` y terminar tras `catch/finally`, delegando toda la lógica real a otra función limpia.

```python
# ANTES: mezcla try/catch, persistencia, cálculo y efectos secundarios
def delete_page_and_references(page):
    try:
        if page is not None:
            db.begin()
            db.execute("DELETE FROM pages WHERE id = ?", (page.id,))
            registry.remove_reference(page.name)
            config_keys.delete_key(page.name.make_key())
            db.commit()
    except DatabaseError as exc:
        db.rollback()
        logger.error(f"Failed deleting {page}: {exc}")
        raise PageDeletionError(page_id=page.id) from exc

# DESPUÉS: Stepdown Rule + SLAP + Manejo de errores aislado
def delete_page(page: Page) -> None:
    try:
        _delete_page_and_all_references(page)
    except DatabaseError as exc:
        _handle_deletion_failure(page, exc)

def _delete_page_and_all_references(page: Page) -> None:
    with db.transaction():
        _remove_page_record(page)
        registry.remove_reference(page.name)
        config_keys.delete_key(page.make_config_key())
```

---

## Receta 3: Erradicar `Flag Arguments` y `null` sin Romper Clientes (Cap. 3 y 7)

**Síntoma**: Funciones como `createBooking(user, room, true)` (`F3`) y métodos que devuelven `null` obligando a chequear `if (res != null)` en 15 sitios (`OA3`).

1. **Para *Flag Arguments* (`F3`, `G15`)**:
   - Extraer dos funciones con intención explícita: `createConfirmedBooking(user, room)` y `createTentativeBooking(user, room)`.
   - Actualizar los invocadores internos. Si `createBooking(user, room, isConfirmed)` es API pública externa, dejarla como puente de 1 línea marcada `@deprecated`.
2. **Para retornos `null` (Cap. 7)**:
   - **Si retorna colección**: devolver siempre lista/mapa vacío inmutable (`[]`, `Collections.emptyList()`).
   - **Si retorna entidad con comportamiento por defecto**: aplicar **Patrón Caso Especial (*Special Case / Null Object*)**:
     ```java
     // En vez de: ExpenseReportMeals expenses = dao.getMeals(emp.getID()); if (expenses != null) ...
     // getMeals() devuelve un MealExpenses real o un PerDiemMealExpenses (Caso Especial):
     MealExpenses expenses = expenseReportDAO.getMeals(employee.getID());
     total += expenses.getTotal(); // Cero ifs, polimorfismo limpio
     ```
   - **Si la ausencia es un caso esperado de búsqueda puntual**: usar `Optional<T>` / `Option<T>` o método explícito `findUserById` vs `getUserByIdOrThrow`.

---

## Receta 4: Refinamiento de Condicionales, Nombres y Orden Temporal — Caso `ComparisonCompactor` (Cap. 15)

Secuencia quirúrgica demostrada por Uncle Bob sobre código que *ya parecía bueno*:
1. **Eliminar codificaciones (`N6`)**: Quitar prefijos `fExpected`, `m_count` → `expected`, `count`.
2. **Encapsular condicionales (`G28`) y positivizarlas (`G29`)**:
   - De `if (expected == null || actual == null || areStringsEqual())` a `if (shouldNotCompact())` y luego invertir a positivo `if (canBeCompacted())`.
3. **Revelar efectos secundarios en el nombre (`N4`, `N7`)** y aplicar **CQS**:
   - Si `compact()` también formatea un mensaje de aserción, renombrar la fachada a `formatCompactedComparison()` y extraer `compactExpectedAndActual()` dedicada únicamente a compactar.
4. **Hacer explícitas las conexiones temporales (`G31`)**:
   - Si `findCommonSuffix()` falla a menos que `findCommonPrefix()` se haya llamado antes, hacer que `findCommonSuffix(int prefixLength)` reciba el resultado de `findCommonPrefix()`, haciendo físicamente imposible invocarlas en orden erróneo.
5. **Encapsular aritmética de límites (`G33`)**:
   - Sustituir `expected.length() - suffixIndex + 1` por conceptos claros (`suffixLength`).

---

## Receta 5: De Mapas Paralelos y `switch` a Polimorfismo — Caso `Args` (Cap. 14)

**Síntoma**: Una clase mantiene `Map<String, Boolean>`, `Map<String, Integer>`, `Map<String, String>` y varios `switch (type)` repetidos en `parse()`, `validate()` y `get()` (`G5`, `G23`).

**Migración segura sin romper tests en ningún paso**:
1. Definir la abstracción común (`ArgumentMarshaler` con `set(Iterator<String> currentArgument)`).
2. Implementar **una sola** variante concreta primero (`BooleanArgumentMarshaler`) y un único mapa polimórfico `Map<Character, ArgumentMarshaler> marshalers` coexistiendo temporalmente con los mapas viejos.
3. Redirigir sólo el caso `boolean` al nuevo `marshaler` y **correr todos los tests**.
4. Migrar uno por uno los demás tipos (`String`, `Integer`, `Double`), corriendo tests en cada paso y borrando cada mapa antiguo en cuanto queda sin referencias.
5. Dejar la creación confinada en **una única factoría** (único lugar donde se mapea el esquema al tipo concreto) y extraer el manejo de errores a su propia clase `ArgsException` (Cap. 7 y 14).

---

## Receta 6: Dividir una "Clase Dios" por Pérdida de Cohesión (Cap. 10)

**Síntoma**: Archivo >300 líneas cuyo rol no puede describirse en 25 palabras sin usar *"y"*, *"o"*, *"pero"* (ej. `SuperDashboard`, `Sql`, `PrintPrimes`).

**Técnica de Cohesión de Uncle Bob**:
1. Extraer las secciones de métodos largos en métodos privados cortos, promoviendo las variables locales compartidas entre ellos a campos privados si es necesario.
2. Observar qué métodos usan qué campos (matriz de cohesión): notarás **clusters disjuntos** (ej. 4 métodos sólo tocan `pageOffset`/`rowsPerPage` y otros 5 métodos sólo tocan `multipliers`/`primes`).
3. Extraer cada cluster (sus campos + sus métodos) a una nueva clase cohesiva con nombre sustantivo preciso (`RowColumnPagePrinter`, `PrimeGenerator`), coordinadas desde un punto de entrada limpio de 10 líneas.

---

## Receta 7: Envolver APIs y Excepciones de Terceros — Límites Limpios (Cap. 7 y 8)

**Síntoma**: Código de negocio repleto de `catch` múltiples de una librería externa (`TimeoutException`, `VendorAuthException`, `SdkNetworkException`) o pasando colecciones crudas `Map<String, Object>` (`OA3`, `OA4`).

```typescript
// ANTES: acoplamiento total al SDK externo en 20 casos de uso
try {
  acmePort.open();
} catch (e) {
  if (e instanceof DeviceResponseException || e instanceof ATM1212UnlockedException || e instanceof GMXError) {
    logger.warn("Port error", e);
  }
}

// DESPUÉS: Wrapper adaptado a las necesidades DEL INVOCADOR (Cap. 7 y 8)
export class LocalPort {
  constructor(private readonly innerPort: ACMEPort) {}

  open(): void {
    try {
      this.innerPort.open();
    } catch (cause) {
      if (this.isRecoverablePortFailure(cause)) {
        throw new PortDeviceFailure("Unable to open local port", { cause });
      }
      throw cause;
    }
  }
}
```
*Beneficio triple*: desacopla el dominio del proveedor, facilita simular fallos en tests y permite cambiar de librería tocando un único archivo.

---

## Receta 8: Saneamiento de Código Concurrente y Asíncrono (Cap. 13 y Apéndice A)

**Síntoma**: Condiciones de carrera esporádicas, locks anidados, estado global mutado por múltiples workers/requests o tareas asíncronas huérfanas (`OA6`).

1. **Separar concurrencia de lógica de negocio (SRP)**: Extraer todos los cálculos y reglas de dominio a funciones puras u objetos sin hilos/locks (POJOs), probarlos al 100% de forma secuencial primero, y dejar el coordinador concurrente como una capa delgada.
2. **Encapsular y minimizar datos compartidos**: Preferir **inmutabilidad y copias de datos** (pasar snapshots o mensajes por colas/canales en lugar de mutar objetos compartidos). Si hay lock, mantener la sección crítica diminuta (jamás hacer I/O de red o disco dentro de un lock).
3. **Bloqueo basado en el servidor (*Server-Based Locking*)**: En lugar de exigir que cada cliente haga `if (!map.containsKey(k)) map.put(k, v)` (condición de carrera clásica), delegar en una operación atómica del servidor/contenedor (`computeIfAbsent`, transacción atómica o *Adapter* thread-safe).
4. **Romper condiciones de *Deadlock***: Si es inevitable adquirir más de un recurso, imponer un **orden global estricto de adquisición** o usar timeouts con retroceso limpio, y garantizar siempre una ruta de **cierre ordenado (*graceful shutdown*)**.

---

## Checklist Final Pre-Entrega de Refactorización

- [ ] Suite de pruebas 100% en verde, rápida (F.I.R.S.T.) y cubriendo condiciones límite (`T5`).
- [ ] Ningún contrato público externo fue roto inadvertidamente.
- [ ] Funciones pequeñas (<20 líneas idealmente), con un solo nivel de abstracción (`G34`) y orden descendente (*Stepdown*).
- [ ] Cero argumentos bandera en funciones nuevas (`F3`), cero retornos `null` nuevos y bloques `try/catch` aislados (Cap. 3 y 7).
- [ ] Clases cohesivas con una sola razón para cambiar (`SRP`) y sin choques de trenes sobre objetos (`G36`).
- [ ] Cero código comentado (`C5`), cero variables/funciones muertas (`F4`, `G9`) y formato alineado con las herramientas del equipo (Cap. 5).
