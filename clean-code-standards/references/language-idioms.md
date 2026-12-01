# Adaptación Idiomática de Clean Code por Lenguaje Moderno

*Clean Code* (2008) fue ilustrado mayoritariamente en Java 5. Un ingeniero profesional aplica **la esencia de cada principio** traducida a los modismos modernos del lenguaje del proyecto, evitando trasplantes forzados de Java antiguo.

---

## Tabla Comparativa Rápida de Traducción Idiomática

| Principio Clean Code | TypeScript / JavaScript | Python | Java / C# Moderno | Go | Rust |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **No retornar `null` (Cap. 7)** | Array vacío `[]`, Caso Especial, `Result<T, E>` o unión explícita `User \| undefined` | `[]`, Caso Especial, lanzar excepción de dominio o `T \| None` explícito en búsquedas `find_*` | `List.of()`, Caso Especial, `Optional<T>` (Java) / Nullable Ref Types `T?` (C#) | Retornar slice vacío, valor cero útil o tupla `(val, ok)` / `(val, err)` | `Option<T>` (`Some`/`None`), `Vec::new()` — `null` no existe en Rust seguro |
| **Errores sin códigos mágicos (Cap. 7)** | `Error` subclases con `{ cause }` o tipos `Result` discriminados en bordes funcionales | Excepciones específicas heredando de una excepción base del dominio (`raise ... from exc`) | Excepciones *unchecked* (`RuntimeException`) con causa encadenada | Idioma nativo `if err != nil { return fmt.Errorf("context: %w", err) }` *(no usar `panic` como excepción)* | `Result<T, E>` con `?` y crates/enums de error con contexto (`thiserror`/`anyhow`) |
| **Estructuras de Datos / DTOs (Cap. 6)** | `readonly` interfaces / `type` inmutables (`Readonly<OrderDto>`) | `@dataclass(frozen=True, slots=True)` o `NamedTuple` / Pydantic inmutable | Java `record` / C# `readonly record struct` o `record` | `struct` exportado simple sin lógica acoplada | `struct` con `#[derive(Clone, Debug, PartialEq)]` |
| **Reemplazo de `switch` (Cap. 3, `G23`)** | Polimorfismo por interfaz o *Discriminated Unions* con chequeo exhaustivo `never` | Protocolos (`typing.Protocol`), ABCs o despacho por diccionario de estrategias | Interfaces + Polimorfismo o `sealed interface` + `switch` exhaustivo | Interfaces pequeñas implícitas satisfechas por cada tipo | `trait` para extensión abierta de tipos; `enum` + `match` exhaustivo para tipos cerrados |
| **Imports limpios (`J1` modernizado)** | Imports nombrados explícitos (`import { a, b } from ...`); evitar `import *` salvo namespaces claros | Imports explícitos (PEP 8); **prohibido** `from pkg import *` | Respetar Checkstyle/IDE del equipo | Paquetes cortos y sin imports sin uso (forzado por compilador) | `use crate::module::{TypeA, TypeB};` evitando glob `*` fuera de preludios/tests |
| **Concurrencia y Cierre Limpio (Cap. 13)** | `async/await`, `Promise.allSettled`, inmutabilidad, Workers y cancelación con `AbortSignal` | `asyncio.TaskGroup`, `concurrent.futures`, `multiprocessing` / colas seguras, `with` locks cortos | Virtual Threads / `CompletableFuture` / `Task` + `CancellationToken` y colecciones concurrentes | Goroutines + `chan` ("compartir memoria comunicando") + `context.Context` para cancelación | Ownership/Borrowing (`Send`/`Sync` verificados al compilar), `tokio` + `CancellationToken` |

---

## Directrices Específicas por Ecosistema

### 1. TypeScript y JavaScript
- **No abuses de clases estáticas o clases de un solo método**: En JS/TS los módulos ya encapsulan alcance privado; una función pura exportada es más limpia y simple (4ª regla de Kent Beck) que una clase `InvoiceHelper` artificial (`G18`).
- **Interfaces sin prefijo `I` (`N6`)**: Escribe `PaymentGateway` y `StripePaymentGateway`, nunca `IPaymentGateway`.
- **Promesas seguras (`OA6`)**: Jamás dejes promesas flotantes sin `await` o `.catch()`, y propaga `AbortSignal` en operaciones de red o tareas largas.
- **Pipelines inmutables vs. Demeter (`G36`)**: `orders.filter(isPaid).map(toSummary)` opera sobre colecciones de valores y es código limpio ejemplar; encadenar mutaciones profundas `app.getStore().getSession().getUser().setRole(...)` sí viola Demeter.

### 2. Python
- **Usa Gestión de Contexto (`with`) para Ámbitos Transaccionales (Cap. 7)**: En lugar de `try/finally` manuales para archivos, conexiones, locks o transacciones, implementa y usa *context managers* (`with unit_of_work():`).
- **Parámetros con nombre obligatorios (`*`)**: Para funciones con 2–3 parámetros donde el orden podría confundirse, fuerza *keyword-only arguments* (`def retry_request(url: str, *, max_attempts: int) -> Response:`), pero sigue prohibiendo *boolean flags* que dividan el comportamiento en dos.
- **Tipado expresivo**: Aprovecha `typing.Protocol` para aplicar Inversión de Dependencias (DIP) sin obligar a heredar de clases base pesadas (*structural subtyping*).

### 3. Java y C# Modernos
- **Inmutabilidad por defecto**: Usa `final` / `readonly`, `record` para objetos valor y DTOs (Cap. 6) y colecciones inmutables (`List.copyOf`, `IReadOnlyList<T>`).
- **Inyección por Constructor (Cap. 11)**: Prefiere constructores explícitos sin anotaciones mágicas en campos privados (`@Autowired` en campo oculta dependencias y dificulta instanciar en tests unitarios rápidos `T9`).

### 4. Go
- **No fuerces `try/catch` en Go**: En Go, devolver `(Result, error)` es el diseño fundamental del lenguaje. Aplica el espíritu del Capítulo 7 **envolviendo errores con contexto del llamador** (`fmt.Errorf("charging customer %s: %w", id, err)`), usando errores centinela/tipos propios en límites de dominio (`errors.Is` / `errors.As`) y evitando ignorar errores con `_` (`G4`).
- **Interfaces en el consumidor (DIP + ISP puro)**: En Go las interfaces se definen pequeñas (1–3 métodos) en el paquete que *necesita* la abstracción, no en el paquete que la implementa.

### 5. Rust
- **Tipos que hacen ilegales los estados inválidos (`G27` Estructura sobre convención)**: Modela estados de dominio con `enum` ricos en lugar de structs llenos de campos `Option<T>` y booleanos `is_verified` mutuamente excluyentes.
- **Separación de manejo de errores**: Define errores de dominio concisos por módulo en lugar de propagar strings crudos o tipos de crates externos (`reqwest::Error`, `sqlx::Error`) hacia las capas superiores (Cap. 7 y 8).
