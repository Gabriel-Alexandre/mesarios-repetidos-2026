"""Tira do diário da urna os trechos que o vídeo mostra, com o número de mesário tarjado.

Para cada caso de resultados/CASOS.json, as linhas do dia em que aparece o número em comum (e as linhas de contexto do
registro de mesários), com todo número de 8 ou mais algarismos trocado por [número tarjado].
Saída: resultados/trechos_do_diario/<caso>__<seção>.txt (sem nenhum número de título).
Uso: python ferramentas/trechos_do_diario.py
"""
from __future__ import annotations

import hashlib
import hmac
import io
import json
import re
import sqlite3
import sys
import zipfile
from pathlib import Path

import pandas as pd

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "ferramentas"))
from conferir_casos import DIA, sa, url_log  # noqa: E402
from contar_repeticoes_uf import chave  # noqa: E402

OUT = RAIZ / "resultados" / "trechos_do_diario"
CONTEXTO = re.compile(r"Registrando mes.rios|registro de mes.rios|n.o . eleitor da se..o|. eleitor da se..o|habilitou o eleitor|encerramento")
NUM = re.compile(r"\d{8,}")
CASOS = {"itanhaem-peruibe": ("SP-ITANHAEM-189-123", "SP-PERUIBE-295-207"),
         "ribeira-do-pombal-rio": ("BA-RIBEIRA DO POMBAL-110-40", "RJ-RIO DE JANEIRO-229-53"),
         "sao-paulo-zona-254": ("SP-SAO PAULO-254-154", "SP-SAO PAULO-254-391")}


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    k = chave()
    con = sqlite3.connect(RAIZ / "dados" / "brutos" / "casos" / "logs.sqlite")
    urls = url_log()
    casos = json.load(open(RAIZ / "resultados" / "CASOS.json", encoding="utf-8"))
    for nome, secoes in CASOS.items():
        c = next(c for c in casos if set(secoes) <= set(c["secoes"]))
        cod = c["codigos_em_comum"][0]
        for sec in secoes:
            uf, mun, z, s = sec.split("-")
            u = urls[(c["turno"], uf, mun, int(z), int(s))]
            b = con.execute("SELECT body FROM raw WHERE url=?", (u,)).fetchone()[0]
            zf = zipfile.ZipFile(io.BytesIO(b))
            ls = [l for n in zf.namelist() if n.endswith(".dat") for l in zf.read(n).decode("latin-1").splitlines() if l.startswith(DIA[c["turno"]])]
            sel = []
            for l in ls:
                nums = NUM.findall(l.split("\t")[4] if l.count("\t") >= 4 else l)
                tem = any("c-" + hmac.new(k, x.encode(), hashlib.sha256).hexdigest()[:12] == cod for x in nums if len(x) == 12)
                if tem or (CONTEXTO.search(l) and not nums):
                    p = l.split("\t")
                    texto = NUM.sub("[número tarjado]", p[4]) if len(p) > 4 else NUM.sub("[número tarjado]", l)
                    sel.append(f"{p[0]}\t{texto}")
            (OUT / f"{nome}__{sec.replace(' ', '_')}.txt").write_text("\n".join(sel) + "\n", encoding="utf-8")
            print(nome, sec, len(sel))


if __name__ == "__main__":
    main()
