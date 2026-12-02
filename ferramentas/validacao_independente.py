"""Validação por outro caminho: os números centrais conferidos contra a Arvor (que leu o país inteiro) e contra o
próprio TSE, sem usar a análise deste projeto como fonte.

  1. a contagem nossa por estado (2026) contra a lista da Arvor, no mesmo estado e no mesmo turno
  2. os votos das seções com repetição, somados do boletim de cada seção (outro projeto), contra o total da Arvor
  3. a taxa de erro de digitação que passa nos dígitos: a nossa simulação contra a da Arvor
  4. os 7 pares entre estados: o número em comum nas 2 pontas e onde ele liberou eleitor, contra a Arvor
  5. os 4 pares com eleitor liberado nas 2 pontas
  6. São Paulo, zona 254: o mesmo número nas 10 seções
Saída: resultados/VALIDACAO.json.
Uso: python ferramentas/validacao_independente.py
"""
from __future__ import annotations

import json
from pathlib import Path

import pandas as pd

RAIZ = Path(__file__).resolve().parents[1]
RES = RAIZ / "resultados"
ARVOR = RAIZ / "dados" / "brutos" / "arvor"


def main() -> None:
    itens = []

    def item(nome, ok, detalhe):
        itens.append({"item": nome, "passou": bool(ok), "detalhe": detalhe})

    lista = pd.read_csv(ARVOR / "mesarios_lista_mesarios.csv")
    hist = json.load(open(RES / "HISTORICO_UF.json", encoding="utf-8"))
    for uf in ("AC", "AP", "RR", "DF"):
        for t in ("1", "2"):
            k = f"2026_{t}t_{uf}"
            if k not in hist:
                continue
            arvor = int(((lista[f"UFs {t}º T"].fillna("") == uf) & (lista[f"Seções {t}º T"] >= 2)).sum())
            nosso = hist[k]["numeros_em_2_ou_mais_secoes"]
            dif = abs(nosso - arvor) / max(arvor, 1)
            item(f"{uf} {t}º turno de 2026: números repetidos (nosso × Arvor)", dif <= 0.1, f"{nosso} × {arvor}")

    v = json.load(open(RES / "TESTE_VOTOS.json", encoding="utf-8"))
    rec = pd.read_csv(ARVOR / "zip" / "totais_por_recorte.csv")
    for t in ("1", "2"):
        arv = int(rec[(rec.turno == int(t)) & (rec.recorte == "Qualquer repetição")]["Votos para presidente"].iloc[0])
        nosso = v[f"turno_{t}"]["votos_presidente_nas_secoes_com_repeticao"]
        item(f"{t}º turno: votos nas seções com repetição (boletim de cada seção × Arvor)", nosso == arv, f"{nosso} × {arv}")

    dg = json.load(open(RES / "TESTE_DIGITACAO.json", encoding="utf-8"))
    item("erro de 1 algarismo que passa nos dígitos (nossa simulação × Arvor)", abs(dg["um_algarismo_trocado_que_passa_pct"] - 1.35) <= 0.1,
         f"{dg['um_algarismo_trocado_que_passa_pct']}% × 1,35%")

    casos = json.load(open(RES / "CASOS.json", encoding="utf-8"))
    ev = pd.read_csv(RES / "tabelas" / "casos_eventos.csv")
    est = [c for c in casos if c["tipo"] == "estados_diferentes"]
    est += [c for c in casos if c["tipo"] == "habilitou_nas_2_pontas" and c["secoes"][0].split("-")[0] != c["secoes"][1].split("-")[0]]
    pares = pd.read_csv(ARVOR / "mesarios_pares_municipios.csv")
    n_uf = int((pares.uf_a != pares.uf_b).sum())
    com_numero = sum(1 for c in casos if c["tipo"] == "estados_diferentes" and len(c["codigos_em_comum"]) == 1)
    item("pares entre estados com o número em comum nas 2 pontas (nosso × Arvor)", com_numero == n_uf, f"{com_numero} × {n_uf}")
    e = ev[ev.tipo == "estados_diferentes"]
    uma_ponta = int(e.groupby(["codigo"]).habilitacoes.apply(lambda s: (s > 0).sum() == 1).sum())
    nenhuma = int(e.groupby(["codigo"]).habilitacoes.apply(lambda s: (s > 0).sum() == 0).sum())
    item("pares entre estados: liberou eleitor numa ponta só e em nenhuma (nosso × Arvor 4 e 3)", (uma_ponta, nenhuma) == (4, 3), f"{uma_ponta} e {nenhuma}")
    h2 = [c for c in casos if c["tipo"] == "habilitou_nas_2_pontas"]
    item("pares com eleitor liberado nas 2 pontas (nosso × Arvor)", sum(c["habilitou_nas_2_pontas"] for c in h2) == int(pares.habilitou_em_ambas.sum()),
         f"{sum(c['habilitou_nas_2_pontas'] for c in h2)} × {int(pares.habilitou_em_ambas.sum())}")
    sp = ev[ev.tipo == "sao_paulo_zona_254"]
    item("São Paulo, zona 254: o mesmo número nas 10 seções, sem liberar eleitor", sp.secao.nunique() == 10 and sp.codigo.nunique() == 1 and sp.habilitacoes.sum() == 0,
         f"{sp.secao.nunique()} seções, {sp.codigo.nunique()} número, {int(sp.habilitacoes.sum())} eleitores")

    out = {"passaram": sum(i["passou"] for i in itens), "total": len(itens), "itens": itens}
    (RES / "VALIDACAO.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    for i in itens:
        print("OK " if i["passou"] else "XX ", i["item"], "|", i["detalhe"])
    print(out["passaram"], "de", out["total"])


if __name__ == "__main__":
    main()
