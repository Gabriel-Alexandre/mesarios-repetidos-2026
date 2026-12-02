"""Teste 2 (o erro de digitação): se o mesário erra 1 algarismo do título, a urna sempre percebe?

O título de eleitor tem 12 algarismos: 8 de sequência, 2 do estado (01 a 28) e 2 dígitos verificadores, calculados por
módulo 11 (o 1º sobre a sequência, com pesos 2 a 9; o 2º sobre o estado e o 1º verificador, com pesos 7, 8 e 9; resto
10 vira 0; em SP (01) e MG (02), resto 0 vira 1). Um número que não fecha a conta é recusado pela urna.

A simulação gera títulos válidos ao acaso, troca 1 algarismo (ou inverte 2 vizinhos diferentes) e conta quantos erros
ainda passam na conta, que é o que a urna aceitaria. É a conferência independente da simulação da Arvor (1,35% e 1,12%),
feita sem o dado dela.
Saída: resultados/TESTE_DIGITACAO.json.
Uso: python ferramentas/teste_digitacao.py
"""
from __future__ import annotations

import json
import random
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]


def dvs(seq: str, uf: str) -> str:
    s1 = sum(int(d) * w for d, w in zip(seq, range(2, 10))) % 11
    d1 = 0 if s1 == 10 else s1
    if uf in ("01", "02") and s1 == 0:
        d1 = 1
    s2 = (int(uf[0]) * 7 + int(uf[1]) * 8 + d1 * 9) % 11
    d2 = 0 if s2 == 10 else s2
    if uf in ("01", "02") and s2 == 0:
        d2 = 1
    return f"{d1}{d2}"


def valido(t: str) -> bool:
    uf = t[8:10]
    return 1 <= int(uf) <= 28 and dvs(t[:8], uf) == t[10:]


def main() -> None:
    rng = random.Random(2026)
    n = 400_000
    sub_ok = troca_ok = troca_n = 0
    for _ in range(n):
        seq = f"{rng.randrange(10**8):08d}"
        uf = f"{rng.randint(1, 28):02d}"
        t = seq + uf + dvs(seq, uf)
        i = rng.randrange(12)
        d = rng.choice([c for c in "0123456789" if c != t[i]])
        sub_ok += valido(t[:i] + d + t[i + 1:])
        j = rng.randrange(11)
        if t[j] != t[j + 1]:
            troca_n += 1
            troca_ok += valido(t[:j] + t[j + 1] + t[j] + t[j + 2:])
    res = {"simulacoes": n, "um_algarismo_trocado_que_passa_pct": round(100 * sub_ok / n, 2),
           "vizinhos_invertidos_que_passa_pct": round(100 * troca_ok / troca_n, 2),
           "arvor_um_algarismo_pct": 1.35, "arvor_vizinhos_pct": 1.12,
           "observacao": "os títulos simulados são números ao acaso; a Arvor simulou erros sobre os títulos que estavam nos logs"}
    (RAIZ / "resultados").mkdir(exist_ok=True)
    (RAIZ / "resultados" / "TESTE_DIGITACAO.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    print(res)


if __name__ == "__main__":
    main()
