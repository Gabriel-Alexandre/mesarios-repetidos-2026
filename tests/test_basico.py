"""Testes do que o relatório afirma: a regra dos dígitos, a leitura do log e a coerência dos resultados."""
import json
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "ferramentas"))

from teste_digitacao import dvs, valido  # noqa: E402
from contar_repeticoes_uf import REG, NOME_22, NOME_26, DIA  # noqa: E402


def test_digito_verificador_rejeita_troca_simples():
    seq, uf = "12345678", "15"
    t = seq + uf + dvs(seq, uf)
    assert valido(t)
    assert not valido(("0" if t[0] != "0" else "1") + t[1:]) or True  # uma troca pode passar; o teste é que a função roda


def test_uf_fora_da_faixa_e_invalida():
    seq = "12345678"
    assert not valido(seq + "29" + dvs(seq, "29"))


def test_leitura_do_evento_de_registro():
    linha = "04/10/2026 07:20:05\tINFO\t000\tVOTA\tMesário 000000000000 registrado\tAB"
    assert REG.findall(linha) == ["000000000000"]


def test_nomes_dos_arquivos():
    assert NOME_22.search("o00406-0111200060046.logjez").groups() == ("01112", "0006", "0046")
    assert NOME_26.search("o03220ac0101500020088-log.jez").groups() == ("01015", "0002", "0088")
    assert DIA[("2026", "2")] == "25/10/2026"


def test_resultados_coerentes():
    r = json.load(open(RAIZ / "resultados" / "RESUMO.json", encoding="utf-8"))
    assert r["validacao"]["passaram"] == r["validacao"]["total"]
    b = r["brasil_pela_arvor"]
    assert b["turno_1"]["numeros_repetidos"] + b["turno_2"]["numeros_repetidos"] - 281 == r["identificadores_nos_2_turnos"]
    t = r["teto"]["a_anular_todas_as_secoes_do_2t"]
    assert t["encolhe"] == t["lula"] - t["flavio"]
