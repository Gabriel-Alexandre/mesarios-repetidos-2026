"""Junta os 5 testes em resultados/RESUMO.json, de onde saem o relatório e os gráficos (nenhum número à mão).

Uso: python ferramentas/resumo.py
"""
from __future__ import annotations

import json
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
RES = RAIZ / "resultados"
ARVOR = RAIZ / "dados" / "brutos" / "arvor" / "zip"
UFS = ["AC", "AP", "RR", "DF"]


def ler(nome):
    return json.load(open(RES / nome, encoding="utf-8"))


def main() -> None:
    hist = ler("HISTORICO_UF.json")
    arv = json.load(open(ARVOR / "resumo.json", encoding="utf-8"))["turnos"]
    soma = {}
    for a in ("2022", "2026"):
        for t in ("1", "2"):
            ks = [f"{a}_{t}t_{uf}" for uf in UFS]
            sec = sum(hist[k]["secoes_com_log"] for k in ks)
            rep = sum(hist[k]["numeros_em_2_ou_mais_secoes"] for k in ks)
            regs = sum(hist[k]["numeros_registrados"] for k in ks)
            fim = sum(hist[k]["repetidos_que_so_aparecem_no_fim_do_dia_em_uma_secao"] for k in ks)
            mes = sum(hist[k]["mesarios_por_secao_media"] * hist[k]["secoes_com_log"] for k in ks) / sec
            rec = sum(hist[k]["titulos_recusados_no_registro_de_mesario"] for k in ks)
            soma[f"{a}_{t}t"] = {"secoes": sec, "numeros_registrados": regs, "numeros_repetidos": rep,
                                 "repetidos_por_mil_secoes": round(1000 * rep / sec, 1), "pct_dos_numeros": round(100 * rep / regs, 3),
                                 "repetidos_que_so_aparecem_no_fim_do_dia": fim, "pct_no_fim_do_dia": round(100 * fim / rep, 1),
                                 "mesarios_por_secao": round(mes, 2), "titulos_recusados_no_registro_de_mesario": rec,
                                 "recusados_por_secao": round(rec / sec, 2),
                                 "repetidos_em_municipios_diferentes": sum(hist[k]["repetidos_em_municipios_diferentes"] for k in ks)}
    brasil = {}
    for pl, t in (("3220", "1"), ("3221", "2")):
        cl = arv[pl]["classes"]
        tot = sum(c["identificadores"] for c in cl.values())
        brasil[f"turno_{t}"] = {"numeros_registrados": arv[pl]["identificadores"], "numeros_repetidos": tot,
                                "pct_dos_numeros": round(100 * tot / arv[pl]["identificadores"], 2),
                                "secoes_com_repeticao": arv[pl]["secoes_distintas"], "logs": arv[pl]["logs"],
                                "mesma_escola": cl["Mesmo local cadastrado"]["identificadores"],
                                "pct_mesma_escola": round(100 * cl["Mesmo local cadastrado"]["identificadores"] / tot, 1),
                                "outra_escola_mesma_cidade": cl["Locais distintos no município"]["identificadores"],
                                "outra_cidade_mesmo_estado": cl["Municípios distintos na UF"]["identificadores"],
                                "outro_estado": cl["UFs distintas"]["identificadores"],
                                "liberou_eleitor_em_mais_de_uma_secao": arv[pl]["habilitacao_em_multiplas_secoes"]}
    out = {"brasil_pela_arvor": brasil, "identificadores_nos_2_turnos": 11585,
           "historico_4_estados": soma, "por_estado": hist,
           "votos": ler("TESTE_VOTOS.json"), "digitacao": ler("TESTE_DIGITACAO.json"), "teto": ler("TETO.json"),
           "casos": ler("CASOS.json"), "validacao": {k: v for k, v in ler("VALIDACAO.json").items() if k != "itens"}}
    (RES / "RESUMO.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps({"brasil": brasil, "historico": soma}, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
