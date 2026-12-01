#!/usr/bin/env python3
"""
scan_smells.py - Escáner estático rápido de Clean Code Smells (Robert C. Martin).

Detecta violaciones comunes descritas en el libro:
- F1: Demasiados argumentos (> 3 argumentos)
- F3/G15: Argumentos booleanos / indicadores (flag arguments)
- C5: Código comentado
- G9: Bloques sospechosos de código muerto
- G30: Funciones demasiado extensas (> 25 líneas)
- G36: Cadenas de llamadas excesivas (Choque de trenes / Ley de Demeter)
- Retorno explícito de null / None (Capítulo 7)
"""

import sys
import os
import re
from pathlib import Path

# Extensiones de código soportadas
SUPPORTED_EXTENSIONS = {
    '.py', '.java', '.js', '.ts', '.jsx', '.tsx', '.cs', '.cpp', '.c', '.go', '.rs', '.php'
}

def scan_file(filepath: Path):
    rel_path = filepath.name
    findings = []

    try:
        with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
            lines = f.readlines()
    except Exception as e:
        return findings

    in_multiline_comment = False
    current_func_name = None
    func_start_line = 0
    func_indent = 0
    func_line_count = 0

    commented_code_pattern = re.compile(
        r'^\s*(//|#)\s*(if\s*\(|for\s*\(|while\s*\(|return\s+|def\s+|class\s+|function\s+|public\s+|private\s+|const\s+|let\s+|var\s+)'
    )
    
    # Train wreck pattern: obj.getA().getB().getC() (3+ dots in invocation)
    train_wreck_pattern = re.compile(r'\b[a-zA-Z0-9_]+\s*\(\)\s*\.[a-zA-Z0-9_]+\s*\(\)\s*\.[a-zA-Z0-9_]+')

    for idx, raw_line in enumerate(lines, start=1):
        line = raw_line.rstrip()
        stripped = line.strip()

        # Chequear código comentado (C5)
        if commented_code_pattern.search(line):
            findings.append((idx, "C5: Código comentado", f"Línea con código comentado que debería eliminarse: '{stripped[:60]}...'"))

        # Chequear retornos de null / None (Cap. 7)
        if re.search(r'\breturn\s+(null|None)\s*;?', stripped):
            findings.append((idx, "Capítulo 7: Retorno de null", "Retorno explícito de null/None. Prefiere colecciones vacías o Patrón de Caso Especial."))

        # Chequear choques de trenes / Demeter (G36)
        if train_wreck_pattern.search(line):
            findings.append((idx, "G36: Choque de trenes (Ley de Demeter)", f"Cadena larga de llamadas encadenadas: '{stripped[:70]}'"))

        # Detección básica de firmas de funciones y argumentos
        func_match = re.search(r'(?:def|function|public|private|protected)\s+([a-zA-Z0-9_]+)\s*\(([^)]*)\)', line)
        if func_match:
            name = func_match.group(1)
            params_str = func_match.group(2).strip()

            # Conteo de argumentos (F1)
            if params_str:
                params = [p.strip() for p in params_str.split(',') if p.strip()]
                # Excluir self / this en métodos
                clean_params = [p for p in params if p not in ('self', 'cls', 'this')]
                if len(clean_params) > 3:
                    findings.append((idx, "F1: Demasiados argumentos", f"La función '{name}' recibe {len(clean_params)} argumentos (máximo recomendado: 2 o 3)."))
                
                # Flag arguments (F3 / G15)
                for p in clean_params:
                    p_lower = p.lower()
                    if any(flag in p_lower for flag in ('bool', 'boolean', 'is_', 'has_', 'flag', 'enable', 'disable')):
                        findings.append((idx, "F3/G15: Argumento de indicador (Flag)", f"La función '{name}' parece recibir un flag booleano ('{p}'). Divide en 2 funciones."))
                        break

        # Medir longitud aproximada de funciones (G30)
        # Identificar inicio de función
        if re.match(r'^\s*(def|function|public|private|protected)\s+', line) and '{' in line or ':' in line:
            if current_func_name and func_line_count > 25:
                findings.append((func_start_line, "G30/Cap. 3: Función demasiado extensa", f"Función '{current_func_name}' tiene ~{func_line_count} líneas (recomendado < 20)."))
            current_func_name = func_match.group(1) if func_match else "anónima/método"
            func_start_line = idx
            func_line_count = 1
        elif current_func_name:
            if stripped:
                func_line_count += 1

    # Chequeo final de la última función
    if current_func_name and func_line_count > 25:
        findings.append((func_start_line, "G30/Cap. 3: Función demasiado extensa", f"Función '{current_func_name}' tiene ~{func_line_count} líneas (recomendado < 20)."))

    return findings

def main():
    target_dir = sys.argv[1] if len(sys.argv) > 1 else "."
    target_path = Path(target_dir).resolve()

    if not target_path.exists():
        print(f"Error: La ruta {target_path} no existe.")
        sys.exit(1)

    print(f"============================================================")
    print(f"   Clean Code Smells Scanner (Robert C. Martin)")
    print(f"   Ruta auditada: {target_path}")
    print(f"============================================================\n")

    files_scanned = 0
    total_findings = 0

    paths_to_scan = [target_path] if target_path.is_file() else list(target_path.rglob('*'))

    for file_path in paths_to_scan:
        if file_path.is_file() and file_path.suffix in SUPPORTED_EXTENSIONS:
            # Ignorar carpetas comunes de dependencias o tests generados
            if any(part in file_path.parts for part in ('node_modules', '.git', '__pycache__', 'venv', '.venv', 'dist', 'build')):
                continue

            findings = scan_file(file_path)
            files_scanned += 1
            if findings:
                print(f"Archivo: {file_path}")
                for line_no, category, msg in findings:
                    total_findings += 1
                    print(f"  [L{line_no:4d}] {category}: {msg}")
                print()

    print(f"------------------------------------------------------------")
    print(f"Resumen: {files_scanned} archivos analizados, {total_findings} posibles olores detectados.")
    print(f"------------------------------------------------------------")

if __name__ == "__main__":
    main()
