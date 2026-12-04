#!/usr/bin/env python3
"""Instalador idempotente de reglas persistentes Clean Code (AGENTS.md / GEMINI.md)."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

START_MARKER = "<!-- clean-code-rules:start -->"
END_MARKER = "<!-- clean-code-rules:end -->"

FORMAT_PATHS = {
    "agents": Path("AGENTS.md"),
    "gemini": Path("GEMINI.md"),
    "modular": Path(".agents/rules/clean-code.md"),
}


def template_path() -> Path:
    return Path(__file__).resolve().parent.parent / "resources" / "AGENTS.md"


def resolve_destination(project_dir: Path, fmt: str, scope: str) -> Path:
    if scope == "global":
        return Path.home() / ".gemini" / "config" / "AGENTS.md"
    return project_dir.resolve() / FORMAT_PATHS[fmt]


def build_managed_block(rule_body: str) -> str:
    return f"{START_MARKER}\n{rule_body.strip()}\n{END_MARKER}\n"


def merge_rule_content(existing_text: str, rule_body: str) -> str:
    managed = build_managed_block(rule_body)
    if not existing_text.strip():
        return managed
    if START_MARKER in existing_text and END_MARKER in existing_text:
        before, remainder = existing_text.split(START_MARKER, 1)
        _, after = remainder.split(END_MARKER, 1)
        prefix = f"{before.rstrip()}\n\n" if before.strip() else ""
        suffix = f"\n{after.lstrip()}" if after.strip() else ""
        return f"{prefix}{managed.rstrip()}{suffix}\n"
    return f"{existing_text.rstrip()}\n\n{managed}"


def install_rule(destination: Path, rule_body: str) -> Path:
    destination.parent.mkdir(parents=True, exist_ok=True)
    existing = destination.read_text(encoding="utf-8") if destination.exists() else ""
    updated = merge_rule_content(existing, rule_body)
    destination.write_text(updated, encoding="utf-8")
    return destination


def _parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Instala las reglas persistentes de Clean Code.")
    parser.add_argument("project_dir", nargs="?", default=".", help="Directorio raíz del proyecto destino.")
    parser.add_argument(
        "--format",
        choices=("agents", "gemini", "modular"),
        default="agents",
        help="Archivo destino en el proyecto: AGENTS.md, GEMINI.md o .agents/rules/clean-code.md.",
    )
    parser.add_argument(
        "--global",
        dest="scope",
        action="store_const",
        const="global",
        default="workspace",
        help="Instalar globalmente en ~/.gemini/config/AGENTS.md.",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = _parse_args(sys.argv[1:] if argv is None else argv)
    source = template_path()
    if not source.exists():
        print(f"Error: No se encontró la plantilla '{source}'.", file=sys.stderr)
        return 1
    destination = resolve_destination(Path(args.project_dir), args.format, args.scope)
    install_rule(destination, source.read_text(encoding="utf-8"))
    print(f"Regla Clean Code instalada correctamente en: {destination}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
