#!/usr/bin/env python3
"""Varredura simples antes de publicar o repositório demonstrativo.

Isto não substitui revisão humana nem uma ferramenta dedicada de segredos.
Ele bloqueia os vazamentos mais prováveis: bancos reais citados nos dados,
documentos, e-mails, chaves óbvias e arquivos privados.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKIP_DIRS = {".git", "node_modules", ".cubestore"}
SKIP_FILES = {"verificar_privacidade.py", "package-lock.json"}  # metadados públicos de dependências
FORBIDDEN = [
    r"\bIta[uú]\b",
    r"\bNubank\b",
    r"\bBanco Inter\b",
    r"\bCPF\b",
    r"\b\d{3}\.\d{3}\.\d{3}-\d{2}\b",
    r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
    r"(api[_-]?key|secret|password|senha)\s*[:=]\s*['\"][^'\"]{8,}['\"]",
    r"BEGIN (RSA |OPENSSH |EC )?PRIVATE KEY",
]
ALLOWED_SECRET_PLACEHOLDER = "demo-local-only-change-me"

problems: list[str] = []
for path in ROOT.rglob("*"):
    if any(part in SKIP_DIRS for part in path.parts):
        continue
    if not path.is_file() or path.name in SKIP_FILES:
        continue
    if path.suffix.lower() in {".png", ".jpg", ".jpeg", ".gif", ".zip"}:
        continue
    text = path.read_text(encoding="utf-8", errors="ignore")
    text = text.replace(ALLOWED_SECRET_PLACEHOLDER, "")
    for pattern in FORBIDDEN:
        if re.search(pattern, text, flags=re.IGNORECASE):
            problems.append(f"{path.relative_to(ROOT)}: padrão proibido /{pattern}/")

for private in [ROOT / ".env", ROOT / "data" / "private"]:
    if private.exists():
        problems.append(f"{private.relative_to(ROOT)} existe e não deve ser publicado")

if problems:
    print("Problemas de privacidade encontrados:")
    for problem in problems:
        print("-", problem)
    sys.exit(1)

print("Privacidade: nenhum padrão proibido encontrado na varredura básica.")
print("Lembrete: revisar screenshots e histórico do Git manualmente antes de publicar.")
