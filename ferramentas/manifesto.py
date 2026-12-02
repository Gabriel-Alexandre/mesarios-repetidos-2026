"""Escreve dados/MANIFESTO.json: o tamanho e o sha256 de cada arquivo baixado (a Arvor e os logs dos casos).
Os arquivos de urna por estado ficam em dados/MANIFESTO_ZIPS.json (baixar_zips_uf.py).

Uso: python ferramentas/manifesto.py
"""
from __future__ import annotations

import hashlib
import json
import sqlite3
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
ARVOR = RAIZ / "dados" / "brutos" / "arvor"
BASE = "https://brasil.arvor.co/auditoria-2026/"


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def main() -> None:
    man = {"arvor": {}, "logs_dos_casos": [], "observacao": "baixados em 02/12/2026; os brutos ficam fora do git (dados/brutos/)"}
    for p in sorted(ARVOR.glob("*.*")):
        url = BASE + p.name.replace("_", "/", 1)
        man["arvor"][p.name] = {"url": url, "bytes": p.stat().st_size, "sha256": sha(p)}
    con = sqlite3.connect(RAIZ / "dados" / "brutos" / "casos" / "logs.sqlite")
    for url, quando, nb, h in con.execute("SELECT url, fetched_utc, nbytes, sha256 FROM raw ORDER BY url"):
        man["logs_dos_casos"].append({"url": url, "baixado_utc": quando, "bytes": nb, "sha256": h})
    (RAIZ / "dados" / "MANIFESTO.json").write_text(json.dumps(man, ensure_ascii=False, indent=1), encoding="utf-8")
    print(len(man["arvor"]), "arquivos da Arvor;", len(man["logs_dos_casos"]), "logs dos casos")


if __name__ == "__main__":
    main()
