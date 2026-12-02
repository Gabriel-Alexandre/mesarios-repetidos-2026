"""Confere o texto público do projeto: sem travessão, sem as palavras proibidas do assunto e sem número de título.

Uso: python ferramentas/conferir_linguagem.py   (sai com código 1 se achar algo)
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
PROIBIDO = [r"\bmentiu\b", r"\bmentiroso", r"\bfraudou\b", r"\bladr", r"\bnão houve fraude\b", r"\bo TSE escondeu\b"]
ARQS = [*RAIZ.glob("*.md"), *(RAIZ / "docs").glob("*.md"), *(RAIZ / "resultados" / "trechos_do_diario").glob("*.txt")]


def main() -> int:
    erros = []
    for p in ARQS:
        t = p.read_text(encoding="utf-8")
        if "—" in t or "–" in t:
            erros.append(f"{p.name}: travessão")
        for rx in ([] if p.name in ("CLAUDE.md", "REVISAO_ADVERSARIAL.md") else PROIBIDO):  # estes 2 listam o proibido
            if re.search(rx, t, re.I):
                erros.append(f"{p.name}: '{rx}'")
        if re.search(r"(?<!\d)\d{12}(?!\d)", t):
            erros.append(f"{p.name}: número de 12 algarismos")
    for e in erros:
        print(e)
    print("LINGUAGEM OK" if not erros else f"{len(erros)} problema(s)")
    return 1 if erros else 0


if __name__ == "__main__":
    sys.exit(main())
