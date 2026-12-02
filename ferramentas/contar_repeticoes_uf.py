"""Teste 1 (o histórico): o mesmo número de mesário registrado em mais de uma seção no mesmo turno é coisa nova de 2026?

Lê os arquivos de urna por estado de 2022 e de 2026 (baixados por baixar_zips_uf.py), abre o log de cada seção e conta,
com a mesma regra nos dois anos:
  - só as linhas do dia da eleição do arquivo (o log do 2º turno traz o 1º turno junto)
  - os números do evento "Mesário N registrado" (o registro de presença do mesário na urna)
  - quantos números aparecem em 2 ou mais seções do mesmo turno, e se as seções são da mesma zona ou de zonas diferentes
  - quantos mesários diferentes cada seção registrou
  - quantas vezes a urna recusou um título digitado no registro do mesário (o erro de digitação que a urna pega)
⛔ O número nunca sai daqui: vira código por HMAC-SHA256 com a chave local (dados/chave-local.txt, fora do git).

Saída: resultados/HISTORICO_UF.json e resultados/tabelas/historico_uf_repetidos.csv (só códigos).
Uso: python ferramentas/contar_repeticoes_uf.py
"""
from __future__ import annotations

import hashlib
import hmac
import io
import json
import re
import secrets
import tempfile
import zipfile
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import py7zr

RAIZ = Path(__file__).resolve().parents[1]
TSE = RAIZ / "dados" / "brutos" / "tse"
CHAVE = RAIZ / "dados" / "chave-local.txt"
REG = re.compile(r"Mes.rio (\d{12}) registrado")
INVALIDO = re.compile(r"Digitado t.tulo inv.lido para o registro de mes.rio")
MESARIO = re.compile(r"mes.rio", re.I)
NOME_22 = re.compile(r"o\d{5}-(\d{5})(\d{4})(\d{4})\.logjez$")
NOME_26 = re.compile(r"o\d{5}[a-z]{2}(\d{5})(\d{4})(\d{4})-log\.jez$")
# o log do 2º turno traz também o dia do 1º turno (a mesma urna): só contam as linhas do dia da eleição do arquivo
DIA = {("2022", "1"): "02/10/2022", ("2022", "2"): "30/10/2022", ("2026", "1"): "04/10/2026", ("2026", "2"): "25/10/2026"}


def chave() -> bytes:
    if not CHAVE.exists():
        CHAVE.write_text(secrets.token_hex(32))
    return CHAVE.read_text().strip().encode()


def linhas_do_log(b: bytes) -> list[str]:
    if b[:2] == b"PK":
        z = zipfile.ZipFile(io.BytesIO(b))
        nomes = [n for n in z.namelist() if n.endswith(".dat")]
        return [l for n in nomes for l in z.read(n).decode("latin-1").splitlines()]
    with tempfile.TemporaryDirectory() as td, py7zr.SevenZipFile(io.BytesIO(b)) as a:
        a.extractall(td)
        return [l for p in Path(td).rglob("*") if p.is_file() for l in p.read_bytes().decode("latin-1").splitlines()]


def ler_zip(caminho: str) -> dict:
    k = chave()
    nome = Path(caminho).name
    ano = nome[:4]
    dia = DIA[(ano, nome[5])]
    z = zipfile.ZipFile(caminho)
    secoes = {}
    for n in z.namelist():
        m = (NOME_22 if ano == "2022" else NOME_26).search(n)
        if not m:
            continue
        mun, zona, sec = m.groups()
        ls = [l for l in linhas_do_log(z.read(n)) if l.startswith(dia)]
        horas = defaultdict(list)
        for l in ls:
            for x in REG.findall(l):
                horas["c-" + hmac.new(k, x.encode(), hashlib.sha256).hexdigest()[:12]].append(l[11:19])
        regs = set(horas)
        inval = sum(1 for l in ls if MESARIO.search(l) and INVALIDO.search(l))
        secoes[f"{mun}-{zona}-{sec}"] = {"regs": sorted(regs), "invalidos": inval, "zona": f"{mun}-{zona}", "mun": mun,
                                         "horas": {c: sorted(h) for c, h in horas.items()}}
    return {"arquivo": nome, "secoes": secoes}


def resumir(r: dict) -> tuple[dict, list[dict]]:
    onde = defaultdict(set)
    for s, v in r["secoes"].items():
        for c in v["regs"]:
            onde[c].add(s)
    rep = {c: ss for c, ss in onde.items() if len(ss) > 1}
    zonas = lambda ss: {r["secoes"][s]["zona"] for s in ss}
    muns = lambda ss: {r["secoes"][s]["mun"] for s in ss}
    por_secao = Counter(len(v["regs"]) for v in r["secoes"].values())
    # em quantos números repetidos, em pelo menos uma das seções, o número só aparece no fim do dia (16h ou depois):
    # o registro de quem ajudou a fechar a urna de outra seção
    so_no_fim = sum(1 for c, ss in rep.items() if any(min(r["secoes"][s]["horas"][c]) >= "16:00:00" for s in ss))
    secoes_rep = set().union(*rep.values()) if rep else set()
    resumo = {
        "secoes_com_log": len(r["secoes"]),
        "numeros_registrados": len(onde),
        "numeros_em_2_ou_mais_secoes": len(rep),
        "pct_dos_numeros": round(100 * len(rep) / len(onde), 3) if onde else None,
        "secoes_com_repeticao": len(secoes_rep),
        "pct_das_secoes": round(100 * len(secoes_rep) / len(r["secoes"]), 2) if r["secoes"] else None,
        "repetidos_na_mesma_zona": sum(1 for ss in rep.values() if len(zonas(ss)) == 1),
        "repetidos_em_municipios_diferentes": sum(1 for ss in rep.values() if len(muns(ss)) > 1),
        "repetidos_que_so_aparecem_no_fim_do_dia_em_uma_secao": so_no_fim,
        "mesarios_por_secao": {str(k): v for k, v in sorted(por_secao.items())},
        "mesarios_por_secao_media": round(sum(len(v["regs"]) for v in r["secoes"].values()) / len(r["secoes"]), 3),
        "titulos_recusados_no_registro_de_mesario": sum(v["invalidos"] for v in r["secoes"].values()),
    }
    tab = [{"arquivo": r["arquivo"], "codigo": c, "secoes": len(ss), "zonas": len(zonas(ss)), "municipios": len(muns(ss))}
           for c, ss in rep.items()]
    return resumo, tab


def main() -> None:
    chave()
    zips = sorted(str(p) for p in TSE.glob("20*_?t_*.zip"))
    out, tabs = {}, []
    with ProcessPoolExecutor(4) as ex:
        for r in ex.map(ler_zip, zips):
            resumo, tab = resumir(r)
            out[r["arquivo"].removesuffix(".zip")] = resumo
            tabs += tab
            print(r["arquivo"], json.dumps({k: resumo[k] for k in ("secoes_com_log", "numeros_em_2_ou_mais_secoes", "pct_dos_numeros", "repetidos_na_mesma_zona", "repetidos_que_so_aparecem_no_fim_do_dia_em_uma_secao", "mesarios_por_secao_media", "titulos_recusados_no_registro_de_mesario")}), flush=True)
    (RAIZ / "resultados").mkdir(exist_ok=True)
    (RAIZ / "resultados" / "HISTORICO_UF.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    import csv
    (RAIZ / "resultados" / "tabelas").mkdir(exist_ok=True)
    with open(RAIZ / "resultados" / "tabelas" / "historico_uf_repetidos.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["arquivo", "codigo", "secoes", "zonas", "municipios"])
        w.writeheader()
        w.writerows(tabs)


if __name__ == "__main__":
    main()
