"""Baixa do CDN do TSE os arquivos de urna por estado (BU, log, RDV) de 2022 e de 2026, para refazer a contagem dos
números de mesário repetidos nos dois anos com o mesmo método.

Arquivo: https://cdn.tse.jus.br/estatistica/sead/eleicoes/eleicoes<ano>/arqurnatot/bu_imgbu_logjez_rdv_vscmr_<ano>_<t>t_<UF>.zip
Saída: dados/brutos/tse/<ano>_<t>t_<UF>.zip (fora do git: o log traz o número do título digitado) e
dados/MANIFESTO_ZIPS.json (no git) com o tamanho e o sha256 de cada arquivo.
Uso: python ferramentas/baixar_zips_uf.py AC AP RR DF
"""
from __future__ import annotations

import hashlib
import json
import sys
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
OUT = RAIZ / "dados" / "brutos" / "tse"
MAN = RAIZ / "dados" / "MANIFESTO_ZIPS.json"
UA = "mesarios-repetidos-2026 (pesquisa aberta; github.com/Gabriel-Alexandre)"
URL = "https://cdn.tse.jus.br/estatistica/sead/eleicoes/eleicoes{a}/arqurnatot/bu_imgbu_logjez_rdv_vscmr_{a}_{t}t_{uf}.zip"


def baixar(url: str, destino: Path) -> dict:
    h = hashlib.sha256()
    tmp = destino.with_suffix(".parcial")
    with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=120) as r, open(tmp, "wb") as f:
        while bloco := r.read(1 << 20):
            f.write(bloco)
            h.update(bloco)
    tmp.replace(destino)
    return {"url": url, "bytes": destino.stat().st_size, "sha256": h.hexdigest(),
            "baixado_utc": datetime.now(timezone.utc).isoformat(timespec="seconds")}


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    man = json.loads(MAN.read_text(encoding="utf-8")) if MAN.exists() else {}
    for uf in sys.argv[1:]:
        for a in ("2022", "2026"):
            for t in ("1", "2"):
                nome = f"{a}_{t}t_{uf}.zip"
                if nome in man and (OUT / nome).exists():
                    continue
                man[nome] = baixar(URL.format(a=a, t=t, uf=uf), OUT / nome)
                MAN.write_text(json.dumps(man, ensure_ascii=False, indent=1), encoding="utf-8")
                print(nome, man[nome]["bytes"], flush=True)


if __name__ == "__main__":
    main()
