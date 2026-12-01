# Checklist Integral de Calidad Clean Code (Pre-Entrega)

Verifica estos 10 bloques antes de dar por terminada cualquier funcionalidad, clase o revisión:

## 1. Nombres con Sentido (Cap. 2, `N1–N7`)
- [ ] ¿Cada nombre revela intención (*por qué existe, qué hace y cómo se usa*) sin requerir comentarios?
- [ ] ¿Están libres de palabras ruido (`Data`, `Info`, `Object`, `Manager`, `Processor`, `Helper`) y desinformación?
- [ ] ¿Las clases/tipos son sustantivos y las funciones son verbos o frases verbales?
- [ ] ¿Se usa una única palabra consistente por concepto en todo el proyecto (sin mezclar `get`/`fetch`/`retrieve` ni hacer *punning*)?
- [ ] ¿Están libres de notación húngara y prefijos `m_`, `f_` o `I` innecesarios?
- [ ] ¿La longitud de cada variable es proporcional al tamaño de su ámbito (`N5`)?

## 2. Funciones y Estructura (Cap. 3, `F1–F4`, `G30`, `G34`)
- [ ] ¿Cada función mide idealmente menos de 20 líneas y tiene como máximo 1–2 niveles de indentación?
- [ ] ¿Hace **una sola cosa** y mantiene todas sus instrucciones en un único nivel de abstracción (SLAP)?
- [ ] ¿El archivo sigue la **Regla Descendente (*Stepdown Rule*)** con cada ayudante debajo de quien lo invoca?
- [ ] ¿Recibe 0–2 argumentos (o agrupa >3 en un *Parameter Object*)?
- [ ] ¿Cero argumentos bandera booleanos (`F3`) y cero argumentos de salida mutados (`F2`)?
- [ ] ¿Cumple **Command-Query Separation (CQS)** y carece de efectos secundarios ocultos (`N7`)?

## 3. Formato y Reglas del Equipo (Cap. 5, `G10`, `G24`)
- [ ] ¿Respeta al 100% el formateador y convenciones existentes del repositorio (`.editorconfig`, Prettier, Ruff, etc.)?
- [ ] ¿El archivo tiene tamaño manejable (~150–300 líneas) y estructura de *Periódico* (titular → sinopsis → detalles)?
- [ ] ¿Las variables locales se declaran justo encima de su primer uso y no hay alineación horizontal artificial?

## 4. Objetos, Datos y Ley de Demeter (Cap. 6, `G14`, `G36`)
- [ ] ¿Está clara la distinción entre **Objetos** (ocultan datos, exponen comportamiento) y **DTOs/Estructuras de Datos** (datos puros inmutables), sin **Híbridos**?
- [ ] ¿Las entidades ORM / *Active Record* están libres de reglas complejas de negocio?
- [ ] ¿Se respeta la **Ley de Demeter** (*Tell, Don't Ask*) sin choques de trenes sobre grafos de objetos?

## 5. Manejo de Errores (Cap. 7)
- [ ] ¿Se usan excepciones con contexto (o `Result`/`error` idiomático) en lugar de códigos mágicos de error?
- [ ] ¿Los bloques `try/catch/finally` están aislados en funciones dedicadas sin mezclar lógica de negocio?
- [ ] ¿El código **jamás devuelve `null` ni pasa `null`** (usando colecciones vacías, *Special Case* u `Option`)?

## 6. Límites con Código de Terceros (Cap. 8)
- [ ] ¿Las librerías externas y sus excepciones están encapsuladas detrás de *Wrappers/Adapters* propios del dominio?
- [ ] ¿Se evita exponer colecciones genéricas crudas o tipos de proveedores externos en la API pública?
- [ ] ¿Existen *Learning Tests* o adaptadores falsos (*Fakes*) para validar integraciones de frontera?

## 7. Clases, Sistemas y Pragmatismo (Cap. 10, 11 y 12)
- [ ] ¿Cada clase cumple **SRP** (describible en ≤25 palabras sin *"y"*, *"o"*, *"pero"*) y mantiene alta cohesión?
- [ ] ¿Los `switch` de tipos fueron sustituidos por polimorfismo o confinados una sola vez en una *Abstract Factory* (`G23`)?
- [ ] ¿Está **separada la construcción del sistema de su uso** (inyección de dependencias / *Composition Root*, sin *lazy init* acoplado)?
- [ ] ¿El diseño evita la sobreingeniería innecesaria (4ª regla de Kent Beck: minimizar clases y métodos superfluos)?

## 8. Concurrencia y Asincronía (Cap. 13 y Apéndice A)
- [ ] ¿La coordinación concurrente/async está separada de la lógica de negocio pura?
- [ ] ¿El estado compartido está encapsulado al mínimo o reemplazado por copias inmutables / paso de mensajes?
- [ ] ¿Las secciones críticas son diminutas (sin I/O dentro de locks), libres de riesgo de *Deadlock* y con *graceful shutdown* / manejo de cancelación?

## 9. Pruebas Unitarias (Cap. 9, `T1–T9`)
- [ ] ¿Cumplen **F.I.R.S.T.**, siguen *Build-Operate-Check* y verifican un solo concepto por prueba?
- [ ] ¿Cubren tanto el flujo feliz como las condiciones de límite (`G3`, `T5`) y caminos de error?
- [ ] ¿Son igual de limpias y legibles que el código de producción (usando un *Testing DSL* claro)?

## 10. Comentarios e Higiene Final (Cap. 4, `C1–C5`, `G4`, `G9`, `G12`)
- [ ] ¿Se eliminó **todo el código comentado** (`C5`), código muerto (`F4`, `G9`) e imports sin uso (`G12`)?
- [ ] ¿Se eliminaron comentarios redundantes/obsoletos dejando únicamente notas de intención real o advertencias críticas?
- [ ] ¿Cero validaciones, tipos o tests desactivados tramposamente (`G4`)?
