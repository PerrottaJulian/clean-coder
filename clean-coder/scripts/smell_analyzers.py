"""Motores de análisis AST (Python) y léxico multi-lenguaje para Clean Code."""

from __future__ import annotations

import ast
import re
from dataclasses import dataclass

FLUENT_METHODS = {
    "map", "filter", "reduce", "flatmap", "foreach", "find", "some", "every",
    "sort", "slice", "join", "split", "trim", "replace", "tolowercase",
    "touppercase", "then", "catch", "finally", "pipe", "stream", "collect",
    "builder", "build", "append", "tostring", "where", "select", "orderby",
}
CONTROL_KEYWORDS = {"if", "for", "while", "switch", "catch", "return", "new", "super"}
FLAG_PREFIXES = ("is_", "has_", "can_", "should_", "flag", "enable", "disable")
BOOL_TOKENS = {"bool", "boolean", "true", "false"}

STRING_LITERAL_RE = re.compile(
    r'"(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\'|`(?:\\.|[^`\\])*`'
)
CHAIN_CALL_RE = re.compile(r"\b\w+(?:\s*\.\s*([a-zA-Z_]\w*)\s*\([^()]*\)){3,}")
ALL_CHAIN_CALLS_RE = re.compile(r"\.\s*([a-zA-Z_]\w*)\s*\(")
RETURN_NULL_RE = re.compile(r"\breturn\s+null\b")
ARROW_FUNC_RE = re.compile(
    r"(?:const|let|var)\s+([a-zA-Z_]\w*)\s*=\s*(?:async\s*)?\(([^)]*)\)\s*=>"
)
DECL_FUNC_RE = re.compile(
    r"^(?:\s*(?:export|public|private|protected|internal|static|async|virtual|override|pub)\s+)*"
    r"(?:function|func|fn)?\s*(?:\([^)]*\)\s*)?([a-zA-Z_]\w*)\s*\(([^)]*)\)[^{;]*\{"
)
NESTING_KEYWORD_RE = re.compile(r"\b(?:if|for|while|switch|try)\b")
PY_BRANCH_NODES = (
    ast.If, ast.For, ast.AsyncFor, ast.While,
    ast.Try, ast.With, ast.AsyncWith, ast.Match,
)


@dataclass(frozen=True)
class ScanConfig:
    max_func_lines: int = 25
    max_file_lines: int = 300
    max_args: int = 3
    max_nesting: int = 3


@dataclass(frozen=True)
class Finding:
    line: int
    code: str
    message: str


@dataclass
class BraceFuncState:
    name: str
    start_line: int
    base_depth: int
    max_nesting: int = 0


class PythonAstScanner:
    def __init__(self, config: ScanConfig) -> None:
        self.config = config

    def scan(self, source: str) -> list[Finding]:
        try:
            tree = ast.parse(source)
        except SyntaxError:
            return []
        findings = self._walk_ast(tree)
        sanitized = _strip_py_comments_and_strings(source)
        findings.extend(find_train_wrecks(sanitized.splitlines()))
        return findings

    def _walk_ast(self, tree: ast.AST) -> list[Finding]:
        findings: list[Finding] = []
        for node in ast.walk(tree):
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                findings.extend(self._inspect_function(node))
            elif isinstance(node, ast.ExceptHandler) and _is_silenced_except(node):
                msg = "Bloque except vacío o genérico sin manejo."
                findings.append(Finding(node.lineno, "G4: Seguridad cancelada", msg))
        return findings

    def _inspect_function(self, node: ast.FunctionDef | ast.AsyncFunctionDef) -> list[Finding]:
        findings: list[Finding] = []
        length = _py_function_length(node)
        if length > self.config.max_func_lines:
            msg = f"'{node.name}' mide {length} líneas (máx. {self.config.max_func_lines})."
            findings.append(Finding(node.lineno, "G30: Función extensa", msg))
        params = _clean_py_params(node)
        if len(params) > self.config.max_args:
            msg = f"'{node.name}' recibe {len(params)} argumentos (máx. {self.config.max_args})."
            findings.append(Finding(node.lineno, "F1: Demasiados argumentos", msg))
        if not node.name.startswith("__") and _has_py_flag_arg(node, params):
            msg = f"'{node.name}' recibe un flag booleano; divídela en 2 funciones."
            findings.append(Finding(node.lineno, "F3/G15: Argumento bandera", msg))
        nesting = _max_py_nesting(node.body)
        if nesting > self.config.max_nesting:
            msg = f"'{node.name}' anida {nesting} niveles (máx. {self.config.max_nesting})."
            findings.append(Finding(node.lineno, "Cap. 3: Anidamiento excesivo", msg))
        findings.extend(_py_null_returns(node))
        return findings


class BraceLanguageScanner:
    def __init__(self, config: ScanConfig) -> None:
        self.config = config
        self.stack: list[BraceFuncState] = []
        self.depth = 0

    def scan(self, lines: list[str]) -> list[Finding]:
        sanitized = _sanitize_c_style_lines(lines)
        findings = find_train_wrecks(sanitized)
        for line_no, line in enumerate(sanitized, start=1):
            if RETURN_NULL_RE.search(line):
                msg = "Prefiere colección vacía, Option o Caso Especial."
                findings.append(Finding(line_no, "Cap. 7: Retorno de null", msg))
            findings.extend(self._process_line(line_no, line))
        return findings

    def _process_line(self, line_no: int, line: str) -> list[Finding]:
        findings: list[Finding] = []
        sig = _match_brace_signature(line)
        if sig and "{" in line:
            findings.extend(self._check_params(line_no, sig[0], sig[1]))
            self.stack.append(BraceFuncState(sig[0], line_no, self.depth))
        if self.stack and NESTING_KEYWORD_RE.search(line) and "{" in line:
            current_nesting = self.depth - self.stack[-1].base_depth
            self.stack[-1].max_nesting = max(self.stack[-1].max_nesting, current_nesting)
        self.depth += line.count("{") - line.count("}")
        findings.extend(self._close_finished_functions(line_no))
        return findings

    def _check_params(self, line_no: int, name: str, raw_params: str) -> list[Finding]:
        params = [p.strip() for p in raw_params.split(",") if p.strip() and p.strip() != "this"]
        findings: list[Finding] = []
        if len(params) > self.config.max_args:
            msg = f"'{name}' recibe {len(params)} argumentos (máx. {self.config.max_args})."
            findings.append(Finding(line_no, "F1: Demasiados argumentos", msg))
        if any(_is_brace_flag_param(p) for p in params):
            msg = f"'{name}' recibe parámetro booleano; divídela en 2 funciones."
            findings.append(Finding(line_no, "F3/G15: Argumento bandera", msg))
        return findings

    def _close_finished_functions(self, line_no: int) -> list[Finding]:
        findings: list[Finding] = []
        while self.stack and self.depth <= self.stack[-1].base_depth:
            fn = self.stack.pop()
            span = line_no - fn.start_line + 1
            if span > self.config.max_func_lines:
                msg = f"'{fn.name}' mide {span} líneas (máx. {self.config.max_func_lines})."
                findings.append(Finding(fn.start_line, "G30: Función extensa", msg))
            if fn.max_nesting > self.config.max_nesting:
                msg = f"'{fn.name}' anida {fn.max_nesting} niveles."
                findings.append(Finding(fn.start_line, "Cap. 3: Anidamiento excesivo", msg))
        return findings


def _clean_py_params(node: ast.FunctionDef | ast.AsyncFunctionDef) -> list[ast.arg]:
    all_args = [*node.args.posonlyargs, *node.args.args, *node.args.kwonlyargs]
    return [arg for arg in all_args if arg.arg not in ("self", "cls")]


def _py_function_length(node: ast.FunctionDef | ast.AsyncFunctionDef) -> int:
    start = node.lineno
    has_doc = (
        len(node.body) > 1
        and isinstance(node.body[0], ast.Expr)
        and isinstance(node.body[0].value, ast.Constant)
        and isinstance(node.body[0].value.value, str)
    )
    if has_doc:
        start = node.body[1].lineno - 1
    return (node.end_lineno or start) - start + 1


def _has_py_flag_arg(node: ast.FunctionDef | ast.AsyncFunctionDef, params: list[ast.arg]) -> bool:
    defaults = [*node.args.defaults, *node.args.kw_defaults]
    if any(isinstance(v, ast.Constant) and isinstance(v.value, bool) for v in defaults):
        return True
    return any(
        (isinstance(a.annotation, ast.Name) and a.annotation.id == "bool")
        or a.arg.lower().startswith(FLAG_PREFIXES)
        for a in params
    )


def _max_py_nesting(statements: list[ast.stmt], current: int = 0) -> int:
    highest = current
    for stmt in statements:
        if isinstance(stmt, PY_BRANCH_NODES):
            highest = max(highest, _max_child_py_nesting(stmt, current + 1))
    return highest


def _max_child_py_nesting(stmt: ast.stmt, level: int) -> int:
    highest = level
    for child in ast.iter_child_nodes(stmt):
        if isinstance(child, (ast.ExceptHandler, ast.match_case)):
            highest = max(highest, _max_py_nesting(child.body, level))
    for attr in ("body", "orelse", "finalbody"):
        highest = max(highest, _max_py_nesting(getattr(stmt, attr, []), level))
    return highest


def _py_null_returns(node: ast.FunctionDef | ast.AsyncFunctionDef) -> list[Finding]:
    return [
        Finding(c.lineno, "Cap. 7: Retorno de None", f"'{node.name}' retorna None explícitamente.")
        for c in _iter_local_scope(node)
        if isinstance(c, ast.Return) and isinstance(c.value, ast.Constant) and c.value.value is None
    ]


def _iter_local_scope(root: ast.AST) -> list[ast.AST]:
    items: list[ast.AST] = []
    for child in ast.iter_child_nodes(root):
        if not isinstance(child, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            items.extend([child, *_iter_local_scope(child)])
    return items


def _is_silenced_except(handler: ast.ExceptHandler) -> bool:
    return handler.type is None or (
        len(handler.body) == 1 and isinstance(handler.body[0], ast.Pass)
    )


def _strip_py_comments_and_strings(source: str) -> str:
    no_docs = re.sub(
        r'"""[\s\S]*?"""|\'\'\'[\s\S]*?\'\'\'',
        lambda m: "\n" * m.group(0).count("\n"),
        source,
    )
    return "\n".join(
        STRING_LITERAL_RE.sub('""', ln).split("#", 1)[0] for ln in no_docs.splitlines()
    )


def _sanitize_c_style_lines(lines: list[str]) -> list[str]:
    no_block = re.sub(
        r"/\*[\s\S]*?\*/",
        lambda m: "\n" * m.group(0).count("\n"),
        "\n".join(lines),
    )
    return [STRING_LITERAL_RE.sub('""', ln).split("//", 1)[0] for ln in no_block.splitlines()]


def find_train_wrecks(sanitized_lines: list[str]) -> list[Finding]:
    findings: list[Finding] = []
    for idx, line in enumerate(sanitized_lines, start=1):
        if CHAIN_CALL_RE.search(line) and _has_non_fluent_chain(line):
            msg = f"Posible violación de Ley de Demeter: '{line.strip()[:65]}'"
            findings.append(Finding(idx, "G36: Choque de trenes", msg))
    return findings


def _has_non_fluent_chain(line: str) -> bool:
    calls = [m.lower() for m in ALL_CHAIN_CALLS_RE.findall(line)]
    non_fluent = [m for m in calls if m not in FLUENT_METHODS and not m.startswith(("with", "set"))]
    return len(non_fluent) >= 3


def _match_brace_signature(line: str) -> tuple[str, str] | tuple[()]:
    arrow = ARROW_FUNC_RE.search(line)
    if arrow:
        return arrow.group(1), arrow.group(2)
    decl = DECL_FUNC_RE.match(line)
    if decl and decl.group(1) not in CONTROL_KEYWORDS:
        return decl.group(1), decl.group(2)
    return ()


def _is_brace_flag_param(param: str) -> bool:
    tokens = set(re.findall(r"[a-zA-Z_]\w*", param.lower()))
    return bool(tokens & BOOL_TOKENS) or any(tok.startswith(FLAG_PREFIXES) for tok in tokens)
