# Checklist de Calidad Clean Code (Uncle Bob)

Utiliza esta lista de verificación antes de finalizar la escritura de cualquier función, clase o módulo nuevo:

## 1. Nombres
- [ ] ¿Los nombres revelan intención clara sin necesidad de comentarios explicativos?
- [ ] ¿Se evitan palabras redundantes o vacías (`Data`, `Info`, `Manager`, `Processor`, `Object`, `variable`)?
- [ ] ¿Las funciones y métodos son verbos o frases verbales (`calculatePay`, `renderPage`)?
- [ ] ¿Las clases son sustantivos o frases nominales (`Employee`, `AddressParser`)?
- [ ] ¿Se evitan prefijos de miembro (`m_`) y de interfaz (`I`)?
- [ ] ¿La longitud del identificador es proporcional a su ámbito (nombres cortos solo en alcances diminutos)?

## 2. Funciones
- [ ] ¿La función tiene menos de 20 líneas (idealmente entre 3 y 8)?
- [ ] ¿El nivel de indentación es de máximo 1 o 2 niveles?
- [ ] ¿La función hace **una sola cosa** y la hace bien?
- [ ] ¿Todas las instrucciones están en el mismo nivel de abstracción (SLAP)?
- [ ] ¿El archivo se lee de arriba hacia abajo (Regla descendente / Stepdown Rule)?
- [ ] ¿Tiene 2 o menos argumentos? (Si tiene 3+, ¿se justificó o agrupó en un objeto de parámetros?)
- [ ] ¿Está completamente libre de argumentos booleanos/flags (`isSuite`, `flag`)?
- [ ] ¿Respeta el principio Command Query Separation (CQS)?
- [ ] ¿Está libre de efectos secundarios inesperados o mutaciones ocultas?

## 3. Manejo de Errores
- [ ] ¿Se usan excepciones en lugar de retornar códigos de error (`E_OK`, `-1`, `false`)?
- [ ] ¿Los bloques `try/catch` están extraídos en funciones dedicadas?
- [ ] ¿El código **nunca devuelve `null`** (devuelve colección vacía, excepción o Caso Especial)?
- [ ] ¿El código **nunca pasa `null`** a métodos de producción?

## 4. Clases y Objetos
- [ ] ¿La clase tiene un único motivo para cambiar (Single Responsibility Principle)?
- [ ] ¿Se puede describir la responsabilidad de la clase en ~25 palabras sin usar "y", "o", "pero"?
- [ ] ¿La cohesión es alta (los métodos manipulan las variables de instancia de la clase)?
- [ ] ¿Se respeta la Ley de Demeter (sin choques de trenes `a.getB().getC().doAction()`)?
- [ ] ¿Se distingue claramente entre Objetos (ocultan datos, exponen conducta) y Estructuras de Datos (exponen datos, sin conducta)?
- [ ] ¿Depende de abstracciones e interfaces y no de implementaciones concretas (DIP)?

## 5. Pruebas Unitarias
- [ ] ¿Se escribieron los tests antes o junto con el código (TDD)?
- [ ] ¿Cumplen las pruebas con F.I.R.S.T. (Rápidas, Independientes, Repetibles, Auto-validables, Puntuales)?
- [ ] ¿Siguen la estructura Build-Operate-Check (Given-When-Then)?
- [ ] ¿Prueban un único concepto por test?
- [ ] ¿Se verificaron las condiciones de límite y casos extremos?

## 6. Comentarios y Código Muerto
- [ ] ¿Se eliminó todo el código comentado? (Sin excepciones)
- [ ] ¿Se eliminaron comentarios redundantes que sólo repiten el código?
- [ ] ¿El código se explica a sí mismo mediante nombres y funciones claras?
