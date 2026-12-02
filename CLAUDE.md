# CLAUDE.md: como operar neste repositório

Projeto aberto da série Investigação Aberta. Comece pelo `ESTADO.md`. A doutrina está em `.cursor/rules/mesarios-repetidos-fundamentos.mdc`.

- ⛔ O número de título de mesário nunca sai de `dados/brutos/`: tudo que é publicado usa o código HMAC (`dados/chave-local.txt`, fora do git) ou o número tarjado.
- ⛔ Número à mão no relatório: tudo sai de `resultados/*.json` por `ferramentas/gerar_relatorio.py`.
- ⛔ *"mentiu"*, *"não houve fraude"* como conclusão geral, julgar intenção. O reel *"diz"*, a Arvor *"conta"*, o diário *"mostra"*.
- Um coletor por vez no TSE (o site devolve 429).
- Rodada nova: registrar em `docs/RODADAS.md`, rodar `validacao_independente.py`, `conferir_linguagem.py` e `python -m pytest -q`.
- Ordem para refazer tudo: `docs/REPLICAR.md`.
