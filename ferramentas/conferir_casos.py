"""Teste 4 (os casos que mais chamam atenção): baixa do TSE o log das seções dos casos que a Arvor destaca e confere, de
forma independente, o que o log mostra.

Os casos: os pares de seções em estados diferentes, os pares de municípios em que o número liberou eleitor nas 2 pontas,
e as 10 seções de São Paulo (zona 254) com o mesmo número no fim do dia do 1º turno.
Para cada par: se há número de mesário em comum, a hora de cada evento dele, quantos eleitores ele liberou em cada ponta e
se a urna anotou que ele não é eleitor da seção.
⛔ O número nunca sai daqui: vira código por HMAC-SHA256 (dados/chave-local.txt).

Saída: dados/brutos/casos/logs.sqlite (fora do git), resultados/CASOS.json e resultados/tabelas/casos_eventos.csv.
Uso: python ferramentas/conferir_casos.py
"""
from __future__ import annotations

import csv
import hashlib
import hmac
import io
import json
import re
import sqlite3
import sys
import time
import unicodedata
import urllib.error
import urllib.request
import zipfile
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "ferramentas"))
from contar_repeticoes_uf import chave  # noqa: E402

ARVOR = RAIZ / "dados" / "brutos" / "arvor"
BRUTOS = RAIZ / "dados" / "brutos" / "casos"
UA = "mesarios-repetidos-2026 (pesquisa aberta; github.com/Gabriel-Alexandre)"
DIA = {"1": "04/10/2026", "2": "25/10/2026"}
EVENTOS = [
    ("registrado", re.compile(r"Mes.rio (\d{12}) registrado")),
    ("habilitou", re.compile(r"Mes.rio (\d{12}) habilitou o eleitor")),
    ("nao_e_eleitor_da_secao", re.compile(r"Mes.rio (\d{12}) n.o . eleitor da se..o")),
    ("e_eleitor_da_secao", re.compile(r"Mes.rio (\d{12}) . eleitor da se..o")),
    ("encerramento", re.compile(r"T.tulo digitado para encerramento: (\d{12})")),
]


def sa(s: str) -> str:
    return unicodedata.normalize("NFKD", str(s)).encode("ascii", "ignore").decode().upper().strip()


def baixar(url: str) -> bytes:
    for tentativa in range(6):
        try:
            time.sleep(0.4)
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=60) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            time.sleep(20 if e.code == 429 else 3 * (tentativa + 1))
        except Exception:
            time.sleep(3 * (tentativa + 1))
    raise RuntimeError(url)


def casos() -> list[dict]:
    p = pd.read_csv(ARVOR / "mesarios_pares_municipios.csv")
    out = []
    for r in p.itertuples():
        tipo = "estados_diferentes" if r.uf_a != r.uf_b else ("habilitou_nas_2_pontas" if r.habilitou_em_ambas else None)
        if tipo:
            out.append({"tipo": tipo, "turno": str(r.turno), "km": r.km,
                        "secoes": [(r.uf_a, sa(r.municipio_a), r.zona_a, r.secao_a), (r.uf_b, sa(r.municipio_b), r.zona_b, r.secao_b)]})
    sp = pd.read_csv(ARVOR / "mesarios_registros_sp_zona_254.csv")
    sp1 = sp[sp.Turno == 1]
    out.append({"tipo": "sao_paulo_zona_254", "turno": "1", "km": None,
                "secoes": [("SP", "SAO PAULO", 254, int(s)) for s in sp1["Seção"]]})
    return out


def url_log() -> dict:
    v = pd.read_csv(ARVOR / "mesarios_votos_por_secao.csv", dtype=str, usecols=["turno", "uf", "zona", "secao", "municipio", "url_log"])
    return {(t, uf.upper(), sa(m), int(z), int(s)): u for t, uf, z, s, m, u in v[["turno", "uf", "zona", "secao", "municipio", "url_log"]].itertuples(index=False)}


def main() -> None:
    BRUTOS.mkdir(parents=True, exist_ok=True)
    con = sqlite3.connect(BRUTOS / "logs.sqlite")
    con.execute("CREATE TABLE IF NOT EXISTS raw (url TEXT PRIMARY KEY, fetched_utc TEXT, nbytes INTEGER, sha256 TEXT, body BLOB)")
    k = chave()
    urls = url_log()
    resultado, linhas = [], []
    for c in casos():
        por_secao = {}
        for uf, mun, z, s in c["secoes"]:
            u = urls.get((c["turno"], uf, mun, int(z), int(s)))
            if u is None:
                por_secao[f"{uf}-{mun}-{z}-{s}"] = None
                continue
            row = con.execute("SELECT body FROM raw WHERE url=?", (u,)).fetchone()
            if row is None:
                b = baixar(u)
                con.execute("INSERT INTO raw VALUES (?,?,?,?,?)", (u, datetime.now(timezone.utc).isoformat(timespec="seconds"), len(b), hashlib.sha256(b).hexdigest(), b))
                con.commit()
            else:
                b = row[0]
            zf = zipfile.ZipFile(io.BytesIO(b))
            ls = [l for n in zf.namelist() if n.endswith(".dat") for l in zf.read(n).decode("latin-1").splitlines() if l.startswith(DIA[c["turno"]])]
            ev = defaultdict(lambda: defaultdict(list))
            for l in ls:
                for nome, rx in EVENTOS:
                    for num in rx.findall(l):
                        cod = "c-" + hmac.new(k, num.encode(), hashlib.sha256).hexdigest()[:12]
                        ev[cod][nome].append(l[11:19])
            por_secao[f"{uf}-{mun}-{z}-{s}"] = ev
        logs = [v for v in por_secao.values() if v is not None]
        comuns = set.intersection(*[set(v) for v in logs]) if len(logs) == len(por_secao) else set()
        if c["tipo"] == "sao_paulo_zona_254":  # o número que está em todas (ou na maioria) das 10
            cont = defaultdict(int)
            for v in logs:
                for cod in v:
                    cont[cod] += 1
            comuns = {cod for cod, n in cont.items() if n >= 5}
        for cod in comuns:
            for sec, v in por_secao.items():
                e = v[cod] if v else {}
                linhas.append({"tipo": c["tipo"], "turno": c["turno"], "codigo": cod, "secao": sec,
                               "registros": "|".join(e.get("registrado", [])), "habilitacoes": len(e.get("habilitou", [])),
                               "primeira_habilitacao": (e.get("habilitou") or [""])[0], "ultima_habilitacao": (e.get("habilitou") or [""])[-1],
                               "nao_e_eleitor_da_secao": len(e.get("nao_e_eleitor_da_secao", [])),
                               "e_eleitor_da_secao": len(e.get("e_eleitor_da_secao", [])),
                               "encerramento": "|".join(e.get("encerramento", []))})
        resultado.append({"tipo": c["tipo"], "turno": c["turno"], "km": c["km"], "secoes": list(por_secao),
                          "logs_lidos": len(logs), "codigos_em_comum": sorted(comuns),
                          "habilitou_nas_2_pontas": any(all((v or {}).get(cod, {}).get("habilitou") for v in por_secao.values()) for cod in comuns)})
    (RAIZ / "resultados" / "CASOS.json").write_text(json.dumps(resultado, ensure_ascii=False, indent=1), encoding="utf-8")
    with open(RAIZ / "resultados" / "tabelas" / "casos_eventos.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(linhas[0]))
        w.writeheader()
        w.writerows(linhas)
    for r in resultado:
        print(r["tipo"], r["turno"], r["km"], r["logs_lidos"], len(r["codigos_em_comum"]), r["habilitou_nas_2_pontas"])


if __name__ == "__main__":
    main()
