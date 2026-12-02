"""Gráficos 1920x1080 do projeto, no estilo da série Investigação Aberta (as cores e as fontes do
investigacao-hipoteses-segundo-turno-2026), numerados depois do g38 da série.

Uso: python ferramentas/graficos.py            ->  resultados/figuras/g39 a g44
     python ferramentas/graficos.py --escuro   ->  resultados/figuras/escuro/ (a versão do vídeo 35: o fundo escuro do estilo
                                                    documental da série, 02/dez/2026; os números são os mesmos)
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

RAIZ = Path(__file__).resolve().parents[1]
OUT = RAIZ / "resultados" / "figuras"
RES = RAIZ / "resultados"
ARVOR = RAIZ / "dados" / "brutos" / "arvor" / "zip"
LULA, FLAVIO, BASE, FUNDO, TEXTO, AMARELO, VERDE = "#C8553D", "#2D6A8A", "#6B6B6B", "#FFFFFF", "#1E1E1E", "#E0B400", "#3D7A4F"
ESCURO = "--escuro" in sys.argv
if ESCURO:
    LULA, FLAVIO, BASE, FUNDO, TEXTO, AMARELO, VERDE = "#D9694F", "#5B9BC4", "#8E8A82", "#0E0E0E", "#F2EFE8", "#FFD84D", "#5FA37A"
    OUT = OUT / "escuro"
REPO = "github.com/Gabriel-Alexandre/mesarios-repetidos-2026"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 22, "axes.edgecolor": "#BBBBBB", "axes.labelcolor": TEXTO,
                     "xtick.color": TEXTO, "ytick.color": TEXTO, "axes.spines.top": False, "axes.spines.right": False,
                     "text.color": TEXTO, "axes.facecolor": FUNDO})
if ESCURO:
    plt.rcParams.update({"axes.edgecolor": "#55524C"})
UFS = ["AC", "AP", "RR", "DF"]


def n(x):
    return f"{int(round(x)):,}".replace(",", ".")


def d(x, c=1):
    return f"{x:.{c}f}".replace(".", ",")


# no vídeo, o selo da série ocupa o canto de cima à esquerda (até 172 px de 1920): na versão escura o título começa depois dele
X_TITULO = 0.115 if ESCURO else 0.05
T_TITULO, T_SUB = (30, 18) if ESCURO else (34, 21)   # e um pouco menor, para caber até a borda direita


def fig(titulo, subtitulo=None):
    f = plt.figure(figsize=(16, 9), dpi=120, facecolor=FUNDO)
    f.text(X_TITULO, 0.93, titulo, fontsize=T_TITULO, weight="bold", color=TEXTO, va="top")
    if subtitulo:
        f.text(X_TITULO, 0.855, subtitulo, fontsize=T_SUB, color=BASE, va="top")
    return f


def rodape(f, fonte):
    f.text(0.05, 0.035, f"Fonte: {fonte}. Análise com a ajuda do Claude. {REPO}", fontsize=10, color=BASE)


def salvar(f, nome):
    OUT.mkdir(parents=True, exist_ok=True)
    f.savefig(OUT / f"{nome}.png", dpi=120, facecolor=FUNDO)
    plt.close(f)


def g39_onde():
    r = json.load(open(ARVOR / "resumo.json", encoding="utf-8"))["turnos"]
    f = fig("Onde estão os números repetidos", "Números de mesário em mais de uma seção no mesmo turno, pelo lugar mais longe da repetição")
    ax = f.add_axes([0.13, 0.2, 0.62, 0.5])
    classes = [("Mesmo local cadastrado", "na mesma escola", VERDE), ("Locais distintos no município", "outra escola", BASE),
               ("Municípios distintos na UF", "outra cidade", AMARELO), ("UFs distintas", "outro estado", LULA)]
    for i, pl in enumerate(("3220", "3221")):
        cl = r[pl]["classes"]
        tot = sum(cl[c]["identificadores"] for c, _, _ in classes)
        esq = 0
        for c, nome, cor in classes:
            v = cl[c]["identificadores"]
            ax.barh(i, v / tot * 100, left=esq, color=cor, height=0.6)
            if v / tot > 0.2:
                ax.text(esq + v / tot * 50, i, f"{nome}: {n(v)} ({d(100 * v / tot)}%)", ha="center", va="center", color="white", fontsize=19, weight="bold")
            esq += v / tot * 100
        outra_escola = cl["Locais distintos no município"]["identificadores"]
        fora = sum(cl[c]["identificadores"] for c, _, _ in classes[2:])
        f.text(0.77, 0.6 - i * 0.29, f"{n(tot)} números\noutra escola: {n(outra_escola)}\noutra cidade: {fora}", fontsize=18, color=TEXTO, va="center")
    ax.set_yticks([0, 1], ["1º turno", "2º turno"])
    ax.set_xlim(0, 100)
    ax.set_xticks([])
    ax.invert_yaxis()
    ax.spines["bottom"].set_visible(False)
    rodape(f, "Arvor Intelligence (resumo.json, 25/11/2026), a partir dos diários das urnas publicados pelo TSE")
    salvar(f, "g39_onde_estao_os_numeros_repetidos")


def _barras_por_uf(f, chave, fmt, ylabel, ylim=None, legenda="upper left"):
    h = json.load(open(RES / "HISTORICO_UF.json", encoding="utf-8"))
    ax = f.add_axes([0.08, 0.17, 0.88, 0.58])
    x, ticks = 0, []
    for uf in UFS:
        for t in ("1", "2"):
            ini = x
            for a, cor in (("2022", BASE), ("2026", FLAVIO)):
                v = h.get(f"{a}_{t}t_{uf}", {}).get(chave)
                if v is None:
                    continue
                ax.bar(x, v, color=cor, width=0.8)
                ax.text(x, v, fmt(v), ha="center", va="bottom", fontsize=14)
                x += 1
            if x > ini:
                ticks.append(((ini + x - 1) / 2, f"{uf}\n{t}º turno"))
            x += 0.8
    ax.set_xticks([p for p, _ in ticks], [r for _, r in ticks], fontsize=15)
    if ylim:
        ax.set_ylim(*ylim)
    ax.set_ylabel(ylabel)
    from matplotlib.patches import Patch
    ax.legend(handles=[Patch(color=BASE, label="2022"), Patch(color=FLAVIO, label="2026")], frameon=False, fontsize=18, loc=legenda, ncol=2)


def g40_historico():
    f = fig("Isso nunca tinha acontecido?", "Números de mesário em 2 ou mais seções do mesmo turno, 2022 e 2026, contados do mesmo jeito")
    _barras_por_uf(f, "numeros_em_2_ou_mais_secoes", n, "números repetidos")
    rodape(f, "TSE, arquivos de urna por estado de 2022 e 2026; o evento 'Mesário N registrado' no dia de cada turno")
    salvar(f, "g40_isso_nunca_tinha_acontecido")


def g41_mesarios_por_secao():
    f = fig("Aumentou o número de mesários?", "Média de mesários registrados por seção, no mesmo estado e no mesmo turno, em 2022 e em 2026")
    _barras_por_uf(f, "mesarios_por_secao_media", lambda v: d(v, 2), "mesários por seção", (0, 5.6), "upper right")
    rodape(f, "TSE, arquivos de urna por estado de 2022 e 2026; números no evento 'Mesário N registrado' por seção")
    salvar(f, "g41_aumentou_o_numero_de_mesarios")


def g42_voto():
    v = json.load(open(RES / "TESTE_VOTOS.json", encoding="utf-8"))
    f = fig("As seções com número repetido votaram diferente?", "A seção com número repetido contra as outras seções da mesma escola")
    for i, (t, rot) in enumerate((("turno_1", "1º turno"), ("turno_2", "2º turno"))):
        r = v[t]
        y = 0.68 - i * 0.28
        f.text(0.06, y, rot, fontsize=28, weight="bold", color=TEXTO)
        f.text(0.06, y - 0.05, f"{n(r['secoes_com_repeticao_comparadas'])} seções com repetição × {n(r['secoes_de_controle'])} sem, nas mesmas {n(r['locais_comparados'])} escolas", fontsize=17, color=BASE)
        f.text(0.06, y - 0.12, f"Lula (entre Lula e Flávio): {d(r['lula_pct_validos_com_repeticao'], 2)}% × {d(r['lula_pct_validos_controle_mesmo_local'], 2)}%", fontsize=22, color=LULA)
        f.text(0.58, y - 0.12, f"na mesma escola: {d(r['diferenca_lula_pp_media_ponderada'], 2)} ponto", fontsize=22, color=TEXTO)
        f.text(0.58, y - 0.17, f"(de {d(r['diferenca_lula_pp_ic95'][0], 2)} a {d(r['diferenca_lula_pp_ic95'][1], 2)}); comparecimento {d(r['diferenca_comparecimento_pp_media_ponderada'], 2)} ponto", fontsize=16, color=BASE)
    f.text(0.06, 0.1, "A diferença é a média de cada seção com repetição contra a das outras seções do mesmo local de votação.", fontsize=16, color=BASE)
    rodape(f, "TSE, boletim de cada seção e local de votação; lista de seções da Arvor Intelligence")
    salvar(f, "g42_as_secoes_votaram_diferente")


def g43_pior_caso():
    t = json.load(open(RES / "TETO.json", encoding="utf-8"))
    dif = t["diferenca_2t_pela_soma_dos_boletins"]
    a = t["a_anular_todas_as_secoes_do_2t"]
    b = t["b_todo_eleitor_liberado_por_numero_repetido_no_2t"]
    f = fig("E se anulasse tudo?", "A diferença do Lula sobre o Flávio no 2º turno, e quanto cada conta do pior caso tiraria dela")
    ax = f.add_axes([0.3, 0.17, 0.66, 0.55])
    barras = [("a diferença\ndo 2º turno", dif, LULA), ("anular as 6.035 seções\ncom número repetido", a["encolhe"], AMARELO),
              ("todo eleitor liberado\npor número repetido", b["habilitacoes"], BASE)]
    for i, (rot, v, cor) in enumerate(barras):
        ax.barh(i, v, color=cor, height=0.6)
        txt = f"{n(v)} votos" if i == 0 else f"{n(v)} votos ({d(100 * v / dif, 1 if i == 1 else 2)}% da diferença)"
        ax.text(v + dif * 0.015, i, txt, va="center", fontsize=19)
    ax.set_yticks(range(3), [r for r, _, _ in barras], fontsize=17)
    ax.invert_yaxis()
    ax.set_xlim(0, dif * 1.6)
    ax.set_xticks([])
    ax.spines["bottom"].set_visible(False)
    rodape(f, "TSE, soma dos boletins do 2º turno; Arvor Intelligence (seções e eleitores liberados pelos números repetidos)")
    salvar(f, "g43_e_se_anulasse_tudo")


def g44_digitacao():
    t = json.load(open(RES / "TETO.json", encoding="utf-8"))["c_erros_de_digitacao"]["turno_1"]
    f = fig("O erro de digitação explica?", "1º turno: os títulos que a urna recusou no registro do mesário, e o que a conta dos dígitos prevê")
    itens = [("a urna recusou", t["titulos_recusados_no_registro_de_mesario"], "títulos digitados errado no registro do mesário"),
             ("1 em cada 74 erros passa", t["erros_estimados_que_passam_na_conta"], "erros que a urna aceitaria como título válido"),
             ("caem no número de outro mesário", t["erros_estimados_que_coincidem_com_outro_mesario"], "o que se espera só pelo erro de digitação"),
             ("achados em outra cidade", t["numeros_repetidos_em_municipios_diferentes"], "números repetidos em municípios diferentes")]
    for i, (a, v, b) in enumerate(itens):
        y = 0.7 - i * 0.15
        f.text(0.06, y, n(v), fontsize=46, weight="bold", color=LULA if i == 3 else FLAVIO, va="center")
        f.text(0.32, y + 0.025, a, fontsize=24, weight="bold", color=TEXTO, va="center")
        f.text(0.32, y - 0.03, b, fontsize=17, color=BASE, va="center")
    rodape(f, "Arvor Intelligence (digitos_eventos.csv, probabilidade_digitacao.json); taxa conferida no TESTE_DIGITACAO.json")
    salvar(f, "g44_o_erro_de_digitacao_explica")


if __name__ == "__main__":
    for g in (g39_onde, g40_historico, g41_mesarios_por_secao, g42_voto, g43_pior_caso, g44_digitacao):
        g()
    print("ok")
