# Suite Profesional de Skills Clean Code para Agentes de IA

Suite de personalización para agentes de programación basada íntegramente en el libro **"Código Limpio: Manual de estilo para el desarrollo ágil de software"** (*Clean Code: A Handbook of Agile Software Craftsmanship*, Capítulos 1–17 y Apéndice A) de **Robert C. Martin ("Uncle Bob")**, adaptada de forma pragmática a ecosistemas modernos (**TypeScript/JS, Python, Java/C#, Go y Rust**).

---

## Arquitectura de la Suite (Principio de Responsabilidad Única — SRP)

La suite divide sus responsabilidades en dos *skills* interconectadas que cubren el ciclo completo de ingeniería de software:

1. **`clean-coder` — Auditoría, Diagnóstico y Refactorización Segura**:
   - **Propósito**: Evaluar deuda técnica, detectar *code smells* estáticos y semánticos, introducir costuras de prueba (*seams*), construir pruebas de caracterización y refactorizar código existente incrementalmente (*baby steps*) protegiendo contratos públicos.
   - **Modos operativos**: Auditoría de Solo Lectura, Boy Scout Quirúrgico y Refactorización Profunda en 5 fases.
   - **Herramienta incluida**: Escáner estático multi-lenguaje (`scan_smells.py`) con análisis AST real para Python y analizador léxico limpio (sin falsos positivos en comentarios, strings ni cadenas fluidas) para TS/JS/Java/C#/Go/Rust/C++/PHP.

2. **`clean-code-standards` — Autoría Limpia, TDD, Arquitectura y Reglas Persistentes**:
   - **Propósito**: Guiar la escritura de código nuevo aplicando las 3 Leyes de TDD, las 4 Reglas del Diseño Sencillo de Kent Beck, nombres con sentido, funciones pequeñas (SLAP/Stepdown/CQS), Antisimetría Datos/Objetos, límites encapsulados, separación de Construcción y Uso (DI) y Concurrencia segura.
   - **Persistencia continua**: Incluye la regla canónica (`resources/AGENTS.md`) y un instalador idempotente (`scripts/install_rules.py`) que configura al agente para aplicar *Clean Code* automáticamente en todos los turnos futuros sin sobrescribir reglas previas del usuario.

---

## Estructura del Repositorio

```text
clean-coder-skill/
├── clean-coder/                              # Skill 1: Auditoría y Refactorización Incremental
│   ├── SKILL.md                              # Modos operativos y flujo metódico de 5 fases
│   ├── references/
│   │   ├── heuristics-and-smells.md          # 66 heurísticas Cap. 17 + olores Cap. 6, 7, 8, 11 y 13
│   │   └── refactoring-playbook.md           # 8 recetas prácticas (Seams, Args, Cohesión, Concurrencia...)
│   └── scripts/
│       ├── scan_smells.py                    # CLI del escáner estático (--json, umbrales configurables)
│       ├── smell_analyzers.py                # Motores de análisis AST (Python) y léxico multi-lenguaje
│       └── test_scan_smells.py               # Suite de pruebas unitarias F.I.R.S.T. del escáner
│
├── clean-code-standards/                     # Skill 2: Autoría Nueva, TDD y Configuración Continua
│   ├── SKILL.md                              # Guía de autoría limpia, arquitectura y activación de reglas
│   ├── references/
│   │   ├── tdd-and-design-principles.md      # Nombres, Formato, SOLID, Límites, Sistemas y Concurrencia
│   │   ├── language-idioms.md                # Equivalencias modernas: TS/JS, Python, Java/C#, Go y Rust
│   │   └── clean-code-checklist.md           # Lista de verificación pre-entrega de 10 dimensiones
│   ├── resources/
│   │   └── AGENTS.md                         # Fuente única de verdad de la regla permanente
│   └── scripts/
│       ├── install_rules.py                  # Instalador no destructivo (AGENTS.md / GEMINI.md / global)
│       └── test_install_rules.py             # Pruebas unitarias F.I.R.S.T. del instalador
│
└── README.md
```

---

## Instalación y Uso

### 1. Instalar las Skills
Copia las carpetas `clean-coder/` y `clean-code-standards/` dentro de:
- **Por proyecto**: `<tu-proyecto>/.agents/skills/`
- **Global (Antigravity)**: `~/.gemini/config/skills/`

### 2. Auditar o refactorizar un proyecto existente (`clean-coder`)
Pide al agente:
> *"Usa `clean-coder` para auditar este repositorio y priorizar los code smells críticos"*  
> *"Refactoriza este servicio con `clean-coder` asegurando pruebas de caracterización primero"*

También puedes ejecutar el escáner directamente:
```bash
python clean-coder/scripts/scan_smells.py <ruta_del_proyecto>
python clean-coder/scripts/scan_smells.py <ruta_del_proyecto> --json
```

### 3. Configurar al agente permanentemente para todo código futuro (`clean-code-standards`)
Ejecuta el instalador idempotente sobre cualquier proyecto (preserva reglas previas si el archivo ya existe):
```bash
# Instalar en AGENTS.md en la raíz del proyecto
python clean-code-standards/scripts/install_rules.py <ruta_del_proyecto>

# O instalar como GEMINI.md / regla modular .agents/rules/clean-code.md / global ~/.gemini/config/AGENTS.md
python clean-code-standards/scripts/install_rules.py <ruta_del_proyecto> --format gemini
python clean-code-standards/scripts/install_rules.py <ruta_del_proyecto> --format modular
python clean-code-standards/scripts/install_rules.py --global
```

---

## Verificación de Calidad Propia (Dogfooding)

Todo el código de este repositorio cumple estrictamente sus propias reglas y cuenta con pruebas automatizadas sin dependencias externas:

```bash
python -m unittest discover -s clean-coder/scripts -p "test_*.py" -v
python -m unittest discover -s clean-code-standards/scripts -p "test_*.py" -v
python clean-coder/scripts/scan_smells.py .
```
