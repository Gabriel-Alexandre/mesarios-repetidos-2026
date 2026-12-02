"""Teste 5 (o pior caso): e se fosse tudo fraude? Quanto da diferença do 2º turno os números repetidos poderiam mexer?

Três contas, da mais dura para a menos dura, todas com o dado da Arvor e o resultado oficial:
  a) anular todas as seções do 2º turno com número de mesário repetido: quanto a diferença Lula × Flávio encolhe
  b) contar como falso todo eleitor que um número repetido liberou no 2º turno, todos para o Lula
  c) os erros de digitação que a urna deixaria passar, pelo número de títulos que ela recusou no registro de mesário
Saída: resultados/TETO.json.
Uso: python ferramentas/teto.py
"""
from __future__ import annotations

import csv
import json
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
ARVOR = RAIZ / "dados" / "brutos" / "arvor" / "zip"
T2 = RAIZ.parent / "investigacao-segundo-turno-2026" / "dados" / "derivados" / "t2_secoes.parquet"  # o boletim de cada seção do 2º turno


def main() -> None:
    rec = {(r["turno"], r["recorte"]): r for r in csv.DictReader(open(ARVOR / "totais_por_recorte.csv", encoding="utf-8"))}
    resumo = json.load(open(ARVOR / "resumo.json", encoding="utf-8"))
    eventos = {(r["turno"], r["acao"]): r for r in csv.DictReader(open(ARVOR / "digitos_eventos.csv", encoding="utf-8"))}
    prob = json.load(open(ARVOR / "probabilidade_digitacao.json", encoding="utf-8"))
    p_passa = prob["cenarios"]["substituicao"]["regional_OBMEP"]["pct"] / 100
    p_coincide = prob["cenarios"]["substituicao"]["coincide_com_outro_registro"]["pct"] / 100
    import pandas as pd
    b = pd.read_parquet(T2, columns=["bu_lula", "bu_flavio"])
    oficial = {"lula": int(b.bu_lula.sum()), "flavio": int(b.bu_flavio.sum())}
    dif = oficial["lula"] - oficial["flavio"]
    r2 = rec[("2", "Qualquer repetição")]
    lula, fla = int(r2["Lula"]), int(r2["Flávio Bolsonaro"])
    out = {
        "diferenca_2t_pela_soma_dos_boletins": dif, "lula_2t": oficial["lula"], "flavio_2t": oficial["flavio"],
        "nota": "a soma dos boletins eletrônicos; as 70 seções sem boletim eletrônico somam 798 votos (rodada 6 do investigacao-hipoteses-segundo-turno-2026)",
        "a_anular_todas_as_secoes_do_2t": {
            "secoes": int(r2["seções"]), "votos": int(r2["Votos para presidente"]), "lula": lula, "flavio": fla,
            "diferenca_depois": dif - (lula - fla), "encolhe": lula - fla, "pct_da_diferenca": round(100 * (lula - fla) / dif, 2)},
        "b_todo_eleitor_liberado_por_numero_repetido_no_2t": {
            "habilitacoes": 5460, "fonte": "relatorio.md da Arvor, 'Os logs atribuem [...] 5.460 no segundo'",
            "pct_da_diferenca": round(100 * 5460 / dif, 3)},
        "c_erros_de_digitacao": {},
    }
    for t, pl in (("1", "3220"), ("2", "3221")):
        recusados = int(eventos[(t, "recusa_registro_sem_numero")]["mensagens"])
        erros = recusados / (1 - p_passa)
        cl = resumo["turnos"][pl]["classes"]
        out["c_erros_de_digitacao"][f"turno_{t}"] = {
            "titulos_recusados_no_registro_de_mesario": recusados,
            "erros_estimados_que_passam_na_conta": round(erros * p_passa),
            "erros_estimados_que_coincidem_com_outro_mesario": round(erros * p_coincide),
            "numeros_repetidos_em_municipios_diferentes": cl["Municípios distintos na UF"]["identificadores"] + cl["UFs distintas"]["identificadores"],
            "numeros_repetidos_no_mesmo_local": cl["Mesmo local cadastrado"]["identificadores"],
            "numeros_registrados_no_turno": resumo["turnos"][pl]["identificadores"],
        }
    (RAIZ / "resultados" / "TETO.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(out, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
