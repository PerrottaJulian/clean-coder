#!/usr/bin/env python3
"""Pruebas unitarias F.I.R.S.T. para scan_smells.py."""

from __future__ import annotations

import io
import json
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

from scan_smells import ScanConfig, main, scan_file, scan_path


class ScanSmellsTests(unittest.TestCase):
    def _scan_snippet(self, suffix: str, content: str, config: ScanConfig = ScanConfig()) -> list[str]:
        with tempfile.TemporaryDirectory() as tmp_dir:
            sample = Path(tmp_dir) / f"sample{suffix}"
            sample.write_text(content, encoding="utf-8")
            return [finding.code for finding in scan_file(sample, config)]

    def test_detects_python_function_smells_via_ast(self) -> None:
        code = (
            "def process(a, b, c, d, is_urgent: bool = False):\n"
            "    # def legacy_fn():\n"
            "    try:\n"
            "        if a:\n"
            "            for x in b:\n"
            "                while c:\n"
            "                    if d:\n"
            "                        return None\n"
            "    except:\n"
            "        pass\n"
        )
        codes = self._scan_snippet(".py", code)
        self.assertIn("F1: Demasiados argumentos", codes)
        self.assertIn("F3/G15: Argumento bandera", codes)
        self.assertIn("C5: Código comentado", codes)
        self.assertIn("Cap. 3: Anidamiento excesivo", codes)
        self.assertIn("Cap. 7: Retorno de None", codes)
        self.assertIn("G4: Seguridad cancelada", codes)

    def test_detects_python_long_function_accurately_even_with_colons(self) -> None:
        body = "\n".join(f"    data_{i}: int = {i}" for i in range(12))
        code = f"def oversized():\n{body}\n"
        codes = self._scan_snippet(".py", code, ScanConfig(max_func_lines=8))
        self.assertIn("G30: Función extensa", codes)

    def test_ignores_comments_strings_and_fluent_pipelines_in_ts(self) -> None:
        code = (
            "// obj.getA().getB().getC() inside a comment must be ignored\n"
            "export function transform(items: string[]): string[] {\n"
            '  const literal = "return null; a.b().c().d()";\n'
            "  return items.filter(Boolean).map((x) => x.trim()).sort();\n"
            "}\n"
        )
        codes = self._scan_snippet(".ts", code)
        self.assertEqual(codes, [])

    def test_detects_ts_train_wreck_null_flag_and_many_args(self) -> None:
        code = (
            "export const createOrder = (a: int, b: int, c: int, d: int, isVip: boolean) => {\n"
            "  const dir = ctxt.getOptions().getScratchDir().getAbsolutePath();\n"
            "  if (!dir) { return null; }\n"
            "  return dir;\n"
            "};\n"
        )
        codes = self._scan_snippet(".ts", code)
        self.assertIn("F1: Demasiados argumentos", codes)
        self.assertIn("F3/G15: Argumento bandera", codes)
        self.assertIn("G36: Choque de trenes", codes)
        self.assertIn("Cap. 7: Retorno de null", codes)

    def test_respects_go_nil_error_idiom_and_supports_json_cli(self) -> None:
        go_code = "func LoadUser(id string) (*User, error) {\n  return user, nil\n}\n"
        self.assertEqual(self._scan_snippet(".go", go_code), [])
        with tempfile.TemporaryDirectory() as tmp_dir:
            bad = Path(tmp_dir) / "bad.java"
            bad.write_text("class A { Object f(boolean flag) { return null; } }\n", encoding="utf-8")
            buf = io.StringIO()
            with redirect_stdout(buf):
                rc = main([str(bad), "--json"])
            payload = json.loads(buf.getvalue())
            self.assertEqual(rc, 0)
            self.assertEqual(len(payload), 1)

    def test_repository_python_code_is_100_percent_clean(self) -> None:
        repo_root = Path(__file__).resolve().parents[2]
        reports = scan_path(repo_root)
        self.assertEqual(reports, [])


if __name__ == "__main__":
    unittest.main()
