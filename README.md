# Suite de Skills Clean Code para Agentes de IA

Basado en el libro **"Código Limpio: Manual de estilo para el desarrollo ágil de software"** (*Clean Code: A Handbook of Agile Software Craftsmanship*) de **Robert C. Martin ("Uncle Bob")**.

---

## 🏛️ ¿Por qué separar estas dos funcionalidades?

Una de las preguntas centrales en el diseño de personalizaciones para agentes de IA (y que concuerda 100% con los principios de *Uncle Bob*) es la **separación de responsabilidades (Single Responsibility Principle - SRP)**:

1. **`clean-coder` (Procedimiento y Refactorización)**:
   - **Naturaleza**: Procedimiento operativo bajo demanda (*Workflow / Playbook*).
   - **Cometido**: Auditar código legado existente, detectar olores (*code smells*), construir una red de seguridad con pruebas de caracterización y refactorizar paso a paso sin romper la funcionalidad.
   - **Activación**: Se dispara cuando el usuario dice: *"revisa este módulo"*, *"refactoriza esta clase"*, *"audita la calidad del proyecto"*, *"elimina la duplicación"*.

2. **`clean-code-standards` (Autoría y Configuración Continua)**:
   - **Naturaleza**: Directrices de autoría de nuevo código (*Craftsmanship*) y configuración persistente (*Rules*).
   - **Cometido**: Guiar el desarrollo guiado por pruebas (TDD), diseño simple de Kent Beck, funciones pequeñas y nombres con sentido al escribir software nuevo. Además, provee la regla permanente (`AGENTS.md` / `GEMINI.md`) para que el agente aplique automáticamente estas prácticas en cualquier respuesta futura.
   - **Activación**: Como skill bajo demanda al diseñar nuevas features, o como regla permanente en la raíz del proyecto.

---

## 📁 Estructura del Repositorio

```text
SKILLS/
├── clean-coder/                         # Skill de Auditoría y Refactorización
│   ├── SKILL.md                         # Instrucciones paso a paso del flujo
│   ├── references/
│   │   ├── heuristics-and-smells.md     # Catálogo C1-C5, F1-F4, G1-G36, N1-N7, T1-T9
│   │   └── refactoring-playbook.md      # Metodología de refinamiento sucesivo
│   └── scripts/
│       └── scan_smells.py               # Escáner estático de olores comunes
│
├── clean-code-standards/                # Skill de Autoría y Configuración
│   ├── SKILL.md                         # Guía de diseño de código nuevo
│   ├── references/
│   │   ├── clean-code-checklist.md      # Lista de verificación rápida
│   │   └── tdd-and-design-principles.md # 3 leyes de TDD, FIRST y SOLID
│   └── resources/
│       ├── AGENTS.md                    # Regla permanente para el agente
│       └── GEMINI.md                    # Versión alternativa de regla
│
└── README.md
```

---

## 🚀 Cómo utilizarlas

### 1. Para auditar y refactorizar un proyecto existente:
Invoca la skill `clean-coder` o pide al agente:
> *"Usa la skill clean-coder para auditar y refactorizar este componente aplicando la regla del boy scout."*

### 2. Para configurar al agente de forma permanente en un proyecto:
Copia el archivo `clean-code-standards/resources/AGENTS.md` a la raíz de tu proyecto como `AGENTS.md` (o `GEMINI.md`). El agente leerá automáticamente estas reglas en cada turno y escribirá todo su código futuro con los estándares de Clean Code sin necesidad de recordárselo.
