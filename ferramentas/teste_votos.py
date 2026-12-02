"""Teste 3 (o voto): as seções em que a Arvor achou número de mesário repetido votaram diferente das outras seções do
MESMO local de votação (a mesma escola, o mesmo bairro, o mesmo eleitorado)?

Se o número repetido fosse um mesário que não existe pondo voto na urna, a seção dele teria mais comparecimento ou
mais voto para um lado do que as seções vizinhas. O teste compara cada seção com repetição com a média das seções sem
repetição do mesmo local, e soma as diferenças (pesadas pelo comparecimento).

Entradas: dados/brutos/arvor/mesarios_votos_por_secao.csv (as seções da Arvor, com o turno), os votos de todas as
seções do país (investigacao-segundo-turno-2026, t1_secoes e t2_secoes) e o local de cada seção
(investigacao-hipoteses-segundo-turno-2026, local_votacao_2026).
Saída: resultados/TESTE_VOTOS.json e resultados/tabelas/votos_por_local.csv.
Uso: python ferramentas/teste_votos.py
"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd

RAIZ = Path(__file__).resolve().parents[1]
REPOS = RAIZ.parent
ARVOR = RAIZ / "dados" / "brutos" / "arvor" / "mesarios_votos_por_secao.csv"
T1 = REPOS / "investigacao-segundo-turno-2026" / "dados" / "derivados" / "t1_secoes.parquet"
T2 = REPOS / "investigacao-segundo-turno-2026" / "dados" / "derivados" / "t2_secoes.parquet"
LOCAL = REPOS / "investigacao-hipoteses-segundo-turno-2026" / "dados" / "derivados" / "local_votacao_2026.parquet"
CH = ["uf", "municipio", "zona", "secao"]


def norm(d: pd.DataFrame) -> pd.DataFrame:
    d = d.copy()
    d["uf"] = d.uf.str.lower()
    for c in ("municipio", "zona", "secao"):
        d[c] = d[c].astype(str).str.lstrip("0").replace("", "0")
    return d


def votos(turno: str) -> pd.DataFrame:
    if turno == "1":
        d = pd.read_parquet(T1)
        d = d.rename(columns={"lula": "lula", "flavio": "flavio"})
    else:
        d = pd.read_parquet(T2).rename(columns={"bu_lula": "lula", "bu_flavio": "flavio"})
    d = norm(d[CH + ["aptos", "comparecimento", "lula", "flavio"]])
    loc = norm(pd.read_parquet(LOCAL, columns=CH + ["turno", "local"]))
    loc = loc[loc.turno == turno].drop(columns="turno").drop_duplicates(CH)
    return d.merge(loc, on=CH, how="left")


def main() -> None:
    a = pd.read_csv(ARVOR, dtype=str).drop(columns="municipio").rename(columns={"mun": "municipio"})
    a = norm(a[["turno"] + CH])
    res, tabs = {}, []
    for t in ("1", "2"):
        v = votos(t)
        rep = a[a.turno == t][CH].drop_duplicates()
        rep["rep"] = True
        v = v.merge(rep, on=CH, how="left")
        v["rep"] = v.rep.fillna(False).astype(bool)
        v = v[v.comparecimento > 0].copy()
        v["valid"] = v.lula + v.flavio
        v["p_lula"] = v.lula / v.valid
        v["p_comp"] = v.comparecimento / v.aptos
        v["chave_local"] = v.uf + "-" + v.municipio + "-" + v.zona + "-" + v.local.astype(str)
        g = v.groupby("chave_local")
        v["n_rep"] = g.rep.transform("sum")
        v["n_sec"] = g.rep.transform("size")
        misto = v[(v.n_rep > 0) & (v.n_rep < v.n_sec)]
        ctrl = misto[~misto.rep].groupby("chave_local").agg(lula_c=("lula", "sum"), valid_c=("valid", "sum"),
                                                             comp_c=("comparecimento", "sum"), aptos_c=("aptos", "sum"))
        tr = misto[misto.rep].merge(ctrl, left_on="chave_local", right_index=True)
        tr["dif_lula_pp"] = 100 * (tr.p_lula - tr.lula_c / tr.valid_c)
        tr["dif_comp_pp"] = 100 * (tr.p_comp - tr.comp_c / tr.aptos_c)
        w = tr.comparecimento
        # intervalo por reamostragem dos locais
        rng = np.random.default_rng(2026)
        locais = tr.chave_local.unique()
        grupos = [grp for _, grp in tr.groupby("chave_local")]
        bs_l, bs_c = [], []
        for _ in range(500):
            amostra = pd.concat([grupos[i] for i in rng.integers(0, len(grupos), len(grupos))])
            ww = amostra.comparecimento
            bs_l.append(np.average(amostra.dif_lula_pp, weights=ww))
            bs_c.append(np.average(amostra.dif_comp_pp, weights=ww))
        res[f"turno_{t}"] = {
            "secoes_com_repeticao_no_arquivo_de_votos": int(v.rep.sum()),
            "secoes_com_repeticao_comparadas": int(len(tr)),
            "locais_comparados": int(len(locais)),
            "secoes_de_controle": int((~misto.rep).sum()),
            "lula_pct_validos_com_repeticao": round(100 * tr.lula.sum() / tr.valid.sum(), 2),
            "lula_pct_validos_controle_mesmo_local": round(100 * ctrl.loc[locais].lula_c.sum() / ctrl.loc[locais].valid_c.sum(), 2),
            "diferenca_lula_pp_media_ponderada": round(float(np.average(tr.dif_lula_pp, weights=w)), 3),
            "diferenca_lula_pp_ic95": [round(float(np.percentile(bs_l, 2.5)), 3), round(float(np.percentile(bs_l, 97.5)), 3)],
            "comparecimento_pct_com_repeticao": round(100 * tr.comparecimento.sum() / tr.aptos.sum(), 2),
            "comparecimento_pct_controle_mesmo_local": round(100 * ctrl.loc[locais].comp_c.sum() / ctrl.loc[locais].aptos_c.sum(), 2),
            "diferenca_comparecimento_pp_media_ponderada": round(float(np.average(tr.dif_comp_pp, weights=w)), 3),
            "diferenca_comparecimento_pp_ic95": [round(float(np.percentile(bs_c, 2.5)), 3), round(float(np.percentile(bs_c, 97.5)), 3)],
            "lula_pct_validos_brasil": round(100 * v.lula.sum() / v.valid.sum(), 2),
            "votos_presidente_nas_secoes_com_repeticao": int(v[v.rep].comparecimento.sum()),
        }
        tr["turno"] = t
        tabs.append(tr[["turno"] + CH + ["chave_local", "comparecimento", "p_lula", "dif_lula_pp", "dif_comp_pp"]])
    (RAIZ / "resultados").mkdir(exist_ok=True)
    (RAIZ / "resultados" / "tabelas").mkdir(exist_ok=True)
    pd.concat(tabs).to_csv(RAIZ / "resultados" / "tabelas" / "votos_por_local.csv", index=False)
    (RAIZ / "resultados" / "TESTE_VOTOS.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(res, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
