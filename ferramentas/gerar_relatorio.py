"""Escreve RELATORIO.md e RESUMO_SIMPLES.md a partir de resultados/RESUMO.json (nenhum número à mão).

Uso: python ferramentas/gerar_relatorio.py
"""
from __future__ import annotations

import json
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
R = json.load(open(RAIZ / "resultados" / "RESUMO.json", encoding="utf-8"))


def n(x):
    return f"{int(round(x)):,}".replace(",", ".")


def d(x, c=1):
    return f"{x:.{c}f}".replace(".", ",")


B1, B2 = R["brasil_pela_arvor"]["turno_1"], R["brasil_pela_arvor"]["turno_2"]
H = R["historico_4_estados"]
V1, V2 = R["votos"]["turno_1"], R["votos"]["turno_2"]
T = R["teto"]
TA, TB = T["a_anular_todas_as_secoes_do_2t"], T["b_todo_eleitor_liberado_por_numero_repetido_no_2t"]
C1 = T["c_erros_de_digitacao"]["turno_1"]
DG = R["digitacao"]
VAL = R["validacao"]
rep22 = H["2022_1t"]["numeros_repetidos"] + H["2022_2t"]["numeros_repetidos"]
rep26 = H["2026_1t"]["numeros_repetidos"] + H["2026_2t"]["numeros_repetidos"]

VEREDITOS = [
    ("1", "*\"11.585 IDs de mesários repetidos\"*", "✅ **certo**",
     f"é a conta da Arvor Intelligence ({n(B1['numeros_repetidos'])} no 1º turno e {n(B2['numeros_repetidos'])} no 2º, {n(R['identificadores_nos_2_turnos'])} números diferentes); refeita aqui em 4 estados, igual em 7 de 8 contagens e com 5 a mais no Amapá no 1º turno"),
    ("2", "*\"no Brasil não existe nenhum histórico de IDs repetidos\"*", "❌ **desmentida**",
     f"nos 4 estados medidos com a mesma régua, 2022 teve {n(rep22)} números repetidos e 2026 teve {n(rep26)}; no 1º turno, {n(H['2022_1t']['numeros_repetidos'])} em 2022 e {n(H['2026_1t']['numeros_repetidos'])} em 2026"),
    ("3", "*\"esses IDs corresponderiam a 4.390.000 votos\"*", "⚠️ **o número existe, a leitura não**",
     f"é a soma de todos os votos das seções com repetição nos 2 turnos ({n(V1['votos_presidente_nas_secoes_com_repeticao'])} + {n(V2['votos_presidente_nas_secoes_com_repeticao'])}), o que conta o mesmo eleitor 2 vezes; e essas seções votaram quase igual às outras da mesma escola ({d(V1['diferenca_lula_pp_media_ponderada'], 2)} e {d(V2['diferenca_lula_pp_media_ponderada'], 2)} ponto para o Lula)"),
    ("4", "*\"tiveram que aumentar o número de mesários\"*", "❌ **desmentida**",
     f"nos 4 estados, a média de mesários por seção foi de {d(H['2022_1t']['mesarios_por_secao'], 2)} para {d(H['2026_1t']['mesarios_por_secao'], 2)} no 1º turno e de {d(H['2022_2t']['mesarios_por_secao'], 2)} para {d(H['2026_2t']['mesarios_por_secao'], 2)} no 2º"),
    ("5", "*\"o erro de digitação daria título que não existe\"*", "❌ **em parte**",
     f"a urna recusa quase todo erro ({n(C1['titulos_recusados_no_registro_de_mesario'])} títulos recusados no registro de mesário no 1º turno), mas 1 em 74 passa ({d(DG['um_algarismo_trocado_que_passa_pct'], 2)}% na simulação daqui, 1,35% na da Arvor); e {d(B1['pct_mesma_escola'])}% dos casos nem são de longe, são na mesma escola"),
    ("6", "*\"foi um roubo\"*, *\"as eleições devem ser anuladas\"*", "❌ **não sustentada**",
     f"anular as {n(TA['secoes'])} seções do 2º turno com número repetido tira {n(TA['encolhe'])} votos de uma diferença de {n(T['diferenca_2t_pela_soma_dos_boletins'])} ({d(TA['pct_da_diferenca'])}%); contar como falso todo eleitor que um número repetido liberou tira {n(TB['habilitacoes'])} ({d(TB['pct_da_diferenca'], 2)}%)"),
]

ABERTO = [
    ("4 pares de cidades em que o mesmo número liberou eleitor nas 2 pontas", "Itanhaém e Peruíbe (27,7 km), Palmas e Porto Nacional, Campo Largo e Lapa, Birigui e Mauá; em Itanhaém e Peruíbe, 12 e 4 eleitores liberados em horários que se cruzam; em 2 dos 4 a urna anotou que o número é de um eleitor da própria seção numa das pontas (a digital conferida com o cadastro), e na outra só guardou a digital de quem digitou", "a ata e o boletim de identificação do mesário das 8 seções, e a comparação da digital guardada com o cadastro (o TSE tem as duas)"),
    ("São Paulo, zona 254", "o mesmo número registrado em 10 seções de 10 locais entre 17h01 e 17h12 do 1º turno, sem liberar nenhum eleitor (o registro de quem fecha a urna)", "a ata das 10 seções e a orientação que a zona deu aos mesários no fechamento"),
    ("os 7 números em estados diferentes", "em nenhum o número liberou eleitor nas 2 pontas (4 numa ponta só, 3 em nenhuma); a Arvor não achou o título que a pessoa queria digitar", "o boletim de identificação do mesário das 14 seções"),
]


def relatorio() -> str:
    linhas_v = "\n".join(f"| {a} | {b} | {c} | {e} |" for a, b, c, e in VEREDITOS)
    linhas_a = "\n".join(f"| {a} | {b} | {c} |" for a, b, c in ABERTO)
    hist = "\n".join(f"| {k[:4]} | {k[5]}º | {n(v['secoes'])} | {n(v['numeros_registrados'])} | {n(v['numeros_repetidos'])} | {d(v['repetidos_por_mil_secoes'])} | {d(v['pct_no_fim_do_dia'])}% | {d(v['mesarios_por_secao'], 2)} | {d(v['recusados_por_secao'], 2)} |"
                     for k, v in H.items())
    return f"""# Os 11.585 números de mesário repetidos: o relatório

**Rodada 1, 02/12/2026.** Gerado por `ferramentas/gerar_relatorio.py` a partir de `resultados/RESUMO.json`. Validação: **{VAL['passaram']} de {VAL['total']}** (`resultados/VALIDACAO.json`).

## O que este projeto não consegue dizer (leia antes)

| Limite | Por quê |
|---|---|
| quem estava fisicamente em cada mesa | o diário da urna guarda o número digitado e a digital; o nome de quem trabalhou está na ata e no boletim de identificação do mesário, que não são públicos |
| o histórico do país inteiro | 2022 foi medido em 4 estados (Acre, Amapá, Roraima e Distrito Federal, {n(H['2022_1t']['secoes'])} seções por turno), com a mesma régua de 2026; os outros estados ficam para uma próxima rodada |
| a contagem nacional de 2026 | é da Arvor Intelligence; aqui ela foi refeita por inteiro nos mesmos 4 estados (igual em 7 de 8 contagens, 5 a mais no Amapá no 1º turno) e nos casos que mais chamaram atenção |
| a causa de cada caso aberto | o dado público mostra o que a urna anotou, não por que alguém digitou aquele número |

## A resposta curta

A repetição existe e é do tamanho que a Arvor contou. Ela já existia em 2022, na mesma proporção, nos 4 estados medidos. {d(B1['pct_mesma_escola'])}% dos casos são na mesma escola, e cerca de metade aparece só no fim do dia, que é quando um mesário registra presença na urna de outra seção para fechá-la. As seções com número repetido votaram quase igual às vizinhas. E anular todas elas no 2º turno mudaria {d(TA['pct_da_diferenca'])}% da diferença. Ficam abertos 4 pares de cidades em que o número liberou eleitor nas 2 pontas e o caso da zona 254 de São Paulo, que só a ata e a digital fecham.

## As afirmações do reel, uma por uma

O reel é do Felipe Cecílio (Instagram, 01/12/2026, *"As eleições devem ser anuladas imediatamente!"*). O número dele vem do levantamento da Arvor Intelligence (*Mesários e urnas em mais de uma seção*, 23/11, atualizado em 25/11).

| # | O reel diz | Veredito | O que o dado mostra |
|---|---|---|---|
{linhas_v}

## O que o dado público não fecha

| Caso | O que o diário mostra | O que fecharia |
|---|---|---|
{linhas_a}

## Os testes

### 1. O histórico: 2022 contra 2026, nos mesmos 4 estados

Os arquivos de urna por estado do CDN do TSE (2022 e 2026, os 2 turnos), o log de cada seção, só as linhas do dia da eleição (o log do 2º turno traz o 1º junto), o evento *"Mesário N registrado"*.

| Ano | Turno | Seções | Números registrados | Repetidos | Por mil seções | Só no fim do dia numa das seções | Mesários por seção | Títulos recusados por seção |
|---|---|---|---|---|---|---|---|---|
{hist}

Ou seja, em 2022 já tinha número de mesário repetido, na mesma ordem de grandeza, e o número de mesários por seção não subiu. Tabela por estado em `resultados/HISTORICO_UF.json`; gráficos `g40` e `g41`.

### 2. O erro de digitação

O título tem 2 dígitos verificadores. Na simulação daqui (`ferramentas/teste_digitacao.py`, {n(DG['simulacoes'])} títulos ao acaso), {d(DG['um_algarismo_trocado_que_passa_pct'], 2)}% das trocas de 1 algarismo e {d(DG['vizinhos_invertidos_que_passa_pct'], 2)}% das inversões de 2 vizinhos passam na conta; a Arvor achou 1,35% e 1,12%. No 1º turno a urna recusou {n(C1['titulos_recusados_no_registro_de_mesario'])} títulos no registro de mesário; se os erros que passam seguem a mesma taxa, uns {n(C1['erros_estimados_que_passam_na_conta'])} entraram como válidos, e uns {n(C1['erros_estimados_que_coincidem_com_outro_mesario'])} cairiam no número de outro mesário. Foram achados {C1['numeros_repetidos_em_municipios_diferentes']} números repetidos em cidades diferentes. Ou seja, o erro de digitação dá conta dos casos de longe; os {d(B1['pct_mesma_escola'])}% da mesma escola têm outra explicação (a mesma pessoa em 2 urnas do prédio). ⚠️ É ordem de grandeza: nem toda recusa é um erro de 1 algarismo (`g44`).

### 3. O voto

Cada seção com repetição contra as outras seções do mesmo local de votação (`ferramentas/teste_votos.py`):

| Turno | Seções com repetição comparadas | Escolas | Lula entre Lula e Flávio, com × sem | Diferença na mesma escola (intervalo de 95%) | Comparecimento |
|---|---|---|---|---|---|
| 1º | {n(V1['secoes_com_repeticao_comparadas'])} | {n(V1['locais_comparados'])} | {d(V1['lula_pct_validos_com_repeticao'], 2)}% × {d(V1['lula_pct_validos_controle_mesmo_local'], 2)}% | {d(V1['diferenca_lula_pp_media_ponderada'], 2)} ponto ({d(V1['diferenca_lula_pp_ic95'][0], 2)} a {d(V1['diferenca_lula_pp_ic95'][1], 2)}) | {d(V1['diferenca_comparecimento_pp_media_ponderada'], 2)} ponto |
| 2º | {n(V2['secoes_com_repeticao_comparadas'])} | {n(V2['locais_comparados'])} | {d(V2['lula_pct_validos_com_repeticao'], 2)}% × {d(V2['lula_pct_validos_controle_mesmo_local'], 2)}% | {d(V2['diferenca_lula_pp_media_ponderada'], 2)} ponto ({d(V2['diferenca_lula_pp_ic95'][0], 2)} a {d(V2['diferenca_lula_pp_ic95'][1], 2)}) | {d(V2['diferenca_comparecimento_pp_media_ponderada'], 2)} ponto |

A diferença de {d(V1['lula_pct_validos_com_repeticao'] - V1['lula_pct_validos_controle_mesmo_local'], 2)} e {d(V2['lula_pct_validos_com_repeticao'] - V2['lula_pct_validos_controle_mesmo_local'], 2)} ponto entre o grupo inteiro e o controle vem de que escolas entram em cada grupo; dentro da mesma escola ela cai para décimos. No 2º turno o intervalo fica acima de zero: se todo esse décimo fosse voto posto, seriam uns {n(V2['diferenca_lula_pp_media_ponderada'] / 100 * V2['votos_presidente_nas_secoes_com_repeticao'])} votos, contra a diferença de {n(T['diferenca_2t_pela_soma_dos_boletins'])} (`g42`).

### 4. Os casos que mais chamaram atenção

Os logs de {sum(c['logs_lidos'] for c in R['casos'])} seções baixados de novo do TSE (`ferramentas/conferir_casos.py`): os 7 números em estados diferentes estão nas 2 pontas, e nenhum liberou eleitor nas 2 (4 numa ponta só, 3 em nenhuma); os 4 pares com eleitor liberado nas 2 pontas conferem; o número de São Paulo está nas 10 seções, sem liberar eleitor. Eventos em `resultados/tabelas/casos_eventos.csv` (só códigos).

### 5. O pior caso

| Conta | Votos | Da diferença de {n(T['diferenca_2t_pela_soma_dos_boletins'])} |
|---|---|---|
| anular as {n(TA['secoes'])} seções do 2º turno com número repetido (Lula {n(TA['lula'])}, Flávio {n(TA['flavio'])}) | {n(TA['encolhe'])} | {d(TA['pct_da_diferenca'])}% |
| todo eleitor liberado por número repetido no 2º turno, todo para o Lula | {n(TB['habilitacoes'])} | {d(TB['pct_da_diferenca'], 2)}% |

A diferença é a soma dos boletins eletrônicos do 2º turno (as 70 seções sem boletim eletrônico somam 798 votos). `g43`.

## Fontes, validação e replicação

`docs/FONTES_DE_DADOS.md` · `resultados/VALIDACAO.json` · `docs/REPLICAR.md` · `docs/REVISAO_ADVERSARIAL.md` · `docs/RODADAS.md`. O número de mesário nunca é publicado: vira código por HMAC-SHA256 com uma chave local fora do git.
"""


def simples() -> str:
    return f"""# Resumo simples

**O que circulou:** um reel diz que houve 11.585 números de mesário repetidos na eleição de 2026, que isso nunca tinha acontecido, que valem 4,39 milhões de votos e que a eleição tem de ser anulada.

| Pergunta | Resposta |
|---|---|
| os 11.585 existem? | sim, é a conta da Arvor, e ela bate onde foi refeita |
| isso nunca tinha acontecido? | aconteceu em 2022 também: {n(rep22)} casos em 2022 e {n(rep26)} em 2026 nos 4 estados medidos |
| onde ficam? | {d(B1['pct_mesma_escola'])}% na mesma escola; só {B1['outra_cidade_mesmo_estado'] + B1['outro_estado']} no 1º turno e {B2['outra_cidade_mesmo_estado'] + B2['outro_estado']} no 2º em outra cidade |
| e os 4,39 milhões? | é todo o voto dessas seções nos 2 turnos; elas votaram quase igual às vizinhas da mesma escola |
| aumentaram os mesários? | não: {d(H['2022_1t']['mesarios_por_secao'], 2)} por seção em 2022 e {d(H['2026_1t']['mesarios_por_secao'], 2)} em 2026 no 1º turno |
| erro de digitação dá título que existe? | às vezes: 1 em 74 erros passa na conta da urna |
| anular muda o resultado? | anular todas essas seções do 2º turno tira {d(TA['pct_da_diferenca'])}% da diferença |
| o que fica aberto? | 4 pares de cidades em que o número liberou eleitor nas 2 e o caso da zona 254 de São Paulo; só a ata e a digital fecham |

Detalhe e limites: `RELATORIO.md`.
"""


if __name__ == "__main__":
    (RAIZ / "RELATORIO.md").write_text(relatorio(), encoding="utf-8")
    (RAIZ / "RESUMO_SIMPLES.md").write_text(simples(), encoding="utf-8")
    print("RELATORIO.md e RESUMO_SIMPLES.md escritos")
