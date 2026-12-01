#!/usr/bin/env python3
"""CLI y coordinador de escaneo de Clean Code Smells (Robert C. Martin)."""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import asdict, dataclass
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from smell_analyzers import BraceLanguageScanner, Finding, PythonAstScanner, ScanConfig  # noqa: E402

SUPPORTED_EXTENSIONS = {
    ".py", ".java", ".js", ".ts", ".jsx", ".tsx",
    ".cs", ".cpp", ".c", ".go", ".rs", ".php",
}
IGNORED_DIRS = {
    "node_modules", ".git", "__pycache__", "venv",
    ".venv", "dist", "build", "target", "coverage",
}
COMMENTED_CODE_RE = re.compile(
    r"^\s*(?://|#)\s*(?:"
    r"(?:if|for|while|switch)\s*\(.+\)\s*\{?|"
    r"(?:def|class)\s+\w+.*:|"
    r"function\s+\w+\s*\(|"
    r"(?:const|let|var)\s+\w+\s*=|"
    r"(?:public|private|protected)\s+\w+.*[;{]|"
    r"return\s+[\w\"'\[\(\{].*;"
    r")\s*$"
)


@dataclass(frozen=True)
class FileReport:
    path: str
    findings: tuple[Finding, ...]


def scan_path(target: Path, config: ScanConfig = ScanConfig()) -> list[FileReport]:
    candidates = [target] if target.is_file() else sorted(target.rglob("*"))
    reports: list[FileReport] = []
    for path in candidates:
        if _is_scannable(path):
            found = scan_file(path, config)
            if found:
                reports.append(FileReport(str(path), tuple(found)))
    return reports


def _is_scannable(path: Path) -> bool:
    return (
        path.is_file()
        and path.suffix.lower() in SUPPORTED_EXTENSIONS
        and not (set(path.parts) & IGNORED_DIRS)
    )


def scan_file(filepath: Path, config: ScanConfig = ScanConfig()) -> list[Finding]:
    source = filepath.read_text(encoding="utf-8", errors="ignore")
    lines = source.splitlines()
    findings = _scan_common_lines(lines, config)
    if filepath.suffix.lower() == ".py":
        ext_findings = PythonAstScanner(config).scan(source)
    else:
        ext_findings = BraceLanguageScanner(config).scan(lines)
    return sorted([*findings, *ext_findings], key=lambda item: (item.line, item.code))


def _scan_common_lines(lines: list[str], config: ScanConfig) -> list[Finding]:
    findings: list[Finding] = []
    if len(lines) > config.max_file_lines:
        msg = f"Tiene {len(lines)} líneas (máx. {config.max_file_lines})."
        findings.append(Finding(1, "Cap. 5: Archivo extenso", msg))
    for line_no, raw in enumerate(lines, start=1):
        if COMMENTED_CODE_RE.match(raw):
            msg = f"Eliminar código comentado: '{raw.strip()[:60]}'"
            findings.append(Finding(line_no, "C5: Código comentado", msg))
    return findings


def _parse_cli_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Escáner estático Clean Code (Robert C. Martin).")
    parser.add_argument("target", nargs="?", default=".", help="Archivo o directorio a auditar.")
    parser.add_argument("--max-func-lines", type=int, default=25)
    parser.add_argument("--max-file-lines", type=int, default=300)
    parser.add_argument("--max-args", type=int, default=3)
    parser.add_argument("--max-nesting", type=int, default=3)
    parser.add_argument("--json", dest="as_json", action="store_true", help="Salida en formato JSON.")
    return parser.parse_args(argv)


def _print_text_report(target: Path, reports: list[FileReport]) -> None:
    total = sum(len(rep.findings) for rep in reports)
    print(f"=== Clean Code Smells Scanner | Ruta: {target} ===")
    for rep in reports:
        print(f"\nArchivo: {rep.path}")
        for item in rep.findings:
            print(f"  [L{item.line:4d}] {item.code}: {item.message}")
    print(f"\nResumen: {len(reports)} archivos con hallazgos, {total} posibles olores detectados.")


def main(argv: list[str] | None = None) -> int:
    args = _parse_cli_args(sys.argv[1:] if argv is None else argv)
    target = Path(args.target).resolve()
    if not target.exists():
        print(f"Error: La ruta '{target}' no existe.", file=sys.stderr)
        return 1
    config = ScanConfig(args.max_func_lines, args.max_file_lines, args.max_args, args.max_nesting)
    reports = scan_path(target, config)
    if args.as_json:
        print(json.dumps([asdict(rep) for rep in reports], ensure_ascii=False, indent=2))
    else:
        _print_text_report(target, reports)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
