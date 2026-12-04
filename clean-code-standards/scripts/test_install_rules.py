#!/usr/bin/env python3
"""Pruebas unitarias F.I.R.S.T. para install_rules.py."""

from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from install_rules import END_MARKER, START_MARKER, install_rule, main, resolve_destination


class InstallRulesTests(unittest.TestCase):
    def test_creates_new_agents_rule_file(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            root = Path(tmp_dir)
            exit_code = main([str(root), "--format", "agents"])
            target = root / "AGENTS.md"
            self.assertEqual(exit_code, 0)
            self.assertTrue(target.exists())
            content = target.read_text(encoding="utf-8")
            self.assertIn(START_MARKER, content)
            self.assertIn("Regla del Boy Scout", content)

    def test_preserves_existing_user_rules_and_updates_idempotently(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            target = Path(tmp_dir) / "GEMINI.md"
            target.write_text("# Reglas propias del equipo\n- Usar PostgreSQL 16\n", encoding="utf-8")
            install_rule(target, "Regla v1")
            install_rule(target, "Regla v2")
            result = target.read_text(encoding="utf-8")
            self.assertIn("Usar PostgreSQL 16", result)
            self.assertNotIn("Regla v1", result)
            self.assertIn("Regla v2", result)
            self.assertEqual(result.count(START_MARKER), 1)
            self.assertEqual(result.count(END_MARKER), 1)

    def test_resolves_modular_and_global_paths(self) -> None:
        proj = Path("/tmp/demo")
        modular = resolve_destination(proj, "modular", "workspace")
        global_dest = resolve_destination(proj, "agents", "global")
        self.assertEqual(modular.parts[-3:], (".agents", "rules", "clean-code.md"))
        self.assertEqual(global_dest, Path.home() / ".gemini" / "config" / "AGENTS.md")


if __name__ == "__main__":
    unittest.main()
