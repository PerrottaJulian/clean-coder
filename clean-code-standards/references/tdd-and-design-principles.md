# TDD y Principios de Diseño de Clean Code

Compendio técnico de los principios arquitectónicos y de ingeniería de software expuestos en *Código Limpio* por Robert C. Martin.

---

## 1. Las Tres Leyes de TDD (Test-Driven Development)

El desarrollo guiado por pruebas genera un bucle de retroalimentación de aproximadamente 30 segundos:

```
[1. Escribir test que falle] ──→ [2. Escribir código mínimo] ──→ [3. Refactorizar con tests verdes]
           ↑                                                                    │
           └────────────────────────────────────────────────────────────────────┘
```

1. **Primera Ley**: No debe crear código de producción hasta que haya creado una prueba de unidad que falle.
2. **Segunda Ley**: No debe crear más de una prueba de unidad que baste como fallida, y no compilar se considera un fallo.
3. **Tercera Ley**: No debe crear más código de producción que el necesario para superar la prueba de fallo actual.

> *"Las pruebas de unidad son las que hacen que el código sea flexible y se pueda mantener y reutilizar. Si tiene pruebas, no tendrá miedo a realizar cambios en el código. Sin pruebas, cada cambio es un posible error."* (Capítulo 9)

---

## 2. Reglas F.I.R.S.T. para Pruebas Limpias

Las pruebas de unidad limpias son tan críticas como el código de producción:
- **Fast (Rápidas)**: Deben ejecutarse a alta velocidad. Si tardan segundos o minutos, los desarrolladores dejarán de correrlas con frecuencia.
- **Independent (Independientes)**: Ningún test debe preparar datos o depender de la ejecución de otro test. Cada test debe poder ejecutarse en aislamiento o en cualquier orden.
- **Repeatable (Repetibles)**: Deben pasar en cualquier máquina, en el pipeline de CI/CD, sin conexión a Internet o en el portátil en un avión.
- **Self-Validating (Auto-validables)**: El resultado debe ser un booleano inequívoco (éxito o fracaso). No debe requerir que un humano inspeccione logs o archivos de salida.
- **Timely (Puntuales)**: Deben redactarse en el momento oportuno: inmediatamente antes del código de producción que satisfará la prueba.

---

## 3. Principios SOLID en Clean Code

### Single Responsibility Principle (SRP) - Responsabilidad Única (Cap. 10)
- Una clase, módulo o función debe tener **una sola razón para cambiar**.
- Una clase con demasiadas responsabilidades (como `SuperDashboard` o clases "Dios") debe dividirse en clases más pequeñas y cohesivas.
- Regla práctica: Describe lo que hace la clase en 25 palabras sin usar conjunciones como *"y"*, *"o"*, *"pero"*.

### Open/Closed Principle (OCP) - Abierto/Cerrado (Cap. 10 y 11)
- Las entidades de software deben estar **abiertas a la extensión pero cerradas a la modificación**.
- Añadir un nuevo comportamiento debe requerir agregar nuevo código (ej. una nueva subclase o implementación de interfaz), no alterar el código existente probado.

### Liskov Substitution Principle (LSP) - Sustitución de Liskov
- Los subtipos deben ser sustituibles por sus tipos base sin alterar la corrección del programa.

### Interface Segregation Principle (ISP) - Segregación de Interfaces (Cap. 8 y 10)
- Los clientes no deben verse forzados a depender de interfaces que no utilizan. Prefiere interfaces específicas y reducidas sobre interfaces monolíticas.

### Dependency Inversion Principle (DIP) - Inversión de Dependencias (Cap. 10 y 11)
- Los módulos de alto nivel no deben depender de los módulos de bajo nivel. Ambos deben depender de abstracciones.
- Las abstracciones no deben depender de los detalles; los detalles deben depender de las abstracciones.

---

## 4. Objetos frente a Estructuras de Datos (Capítulo 6)

Existe una dicotomía y antisimetría fundamental entre objetos y estructuras de datos:

| Característica | Objetos | Estructuras de Datos (DTOs) |
| :--- | :--- | :--- |
| **Encapsulamiento** | Ocultan datos tras abstracciones | Exponen sus datos directamente |
| **Comportamiento** | Exponen métodos y lógica de negocio | Carecen de funciones con significado de negocio |
| **Ventaja principal** | Facilita añadir nuevos **tipos** sin tocar funciones existentes | Facilita añadir nuevas **funciones** sin tocar tipos existentes |
| **Desventaja principal** | Dificulta añadir nuevas funciones (hay que modificar todas las clases) | Dificulta añadir nuevos tipos (hay que modificar todas las funciones) |

**Regla de Uncle Bob**: Nunca crees **estructuras híbridas** (mitad objeto con lógica de negocio y mitad estructura de datos con getters/setters públicos de acceso ciego). Son lo peor de ambos mundos.

---

## 5. La Ley de Demeter (Principio del Mínimo Conocimiento)

Un método `f` de una clase `C` solo debe invocar métodos de:
1. La propia clase `C`.
2. Un objeto creado por `f`.
3. Un objeto pasado como argumento a `f`.
4. Un objeto almacenado en una variable de instancia de `C`.

**Regla mnemotécnica**: *"Habla solo con tus amigos directos, nunca hables con desconocidos."*  
Evita a toda costa los "Choques de trenes":
```java
// INCORRECTO: Choque de trenes
outputDir = ctxt.getOptions().getScratchDir().getAbsolutePath();

// CORRECTO: Ocultar la estructura y delegar
BufferedOutputStream bos = ctxt.createScratchFileStream(fileName);
```

---

## 6. La Regla del Boy Scout en el Día a Día

> *"No basta con escribir código correctamente. El código debe limpiarse con el tiempo... Si todos entregamos el código más limpio de lo que lo hemos recibido, no se corromperá."* (Capítulo 1)

Cada vez que un agente o desarrollador modifique un archivo para agregar una funcionalidad o corregir un bug:
1. Renombra al menos una variable confusa.
2. Extrae una función que haya crecido demasiado.
3. Elimina duplicados si los detectas.
4. Borra comentarios obsoletos o código comentado.
5. Deja el archivo en mejor estado de lo que lo encontraste.
