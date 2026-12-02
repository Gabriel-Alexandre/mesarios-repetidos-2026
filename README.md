# Os 11.585 números de mesário repetidos na eleição de 2026

Projeto aberto da série **Investigação Aberta** (canal do Gabriel Alexandre). Pergunta: os 11.585 números de título de mesário registrados em mais de uma seção no mesmo turno, que um levantamento da Arvor Intelligence achou nos diários das urnas, mostram fraude, como diz um reel que pede a anulação da eleição?

**Comece por:** [`RESUMO_SIMPLES.md`](RESUMO_SIMPLES.md) → [`RELATORIO.md`](RELATORIO.md) → [`docs/LEITURA_DA_IA.md`](docs/LEITURA_DA_IA.md) → `resultados/figuras/`.

## A resposta em uma linha

A repetição existe e é do tamanho que a Arvor contou, mas já existia em 2022 na mesma proporção, 95% dela é na mesma escola, as seções com repetição votaram quase igual às vizinhas, e anular todas elas no 2º turno mudaria 2% da diferença. Ficam abertos 4 pares de cidades e um caso em São Paulo, que só a ata e a digital fecham.

## Os 5 testes

| # | Teste | Script | Resultado |
|---|---|---|---|
| 1 | 2022 contra 2026, com a mesma régua, em 4 estados | `ferramentas/contar_repeticoes_uf.py` | `resultados/HISTORICO_UF.json` |
| 2 | o erro de digitação que passa nos dígitos do título | `ferramentas/teste_digitacao.py` | `resultados/TESTE_DIGITACAO.json` |
| 3 | o voto das seções com repetição contra o das outras seções da mesma escola | `ferramentas/teste_votos.py` | `resultados/TESTE_VOTOS.json` |
| 4 | os casos que mais chamaram atenção, conferidos no log do TSE | `ferramentas/conferir_casos.py` | `resultados/CASOS.json` |
| 5 | o pior caso: anular tudo | `ferramentas/teto.py` | `resultados/TETO.json` |

Validação por outro caminho: `ferramentas/validacao_independente.py` → `resultados/VALIDACAO.json`. Relatório e gráficos por script: `ferramentas/resumo.py`, `ferramentas/gerar_relatorio.py`, `ferramentas/graficos.py`. Como refazer: [`docs/REPLICAR.md`](docs/REPLICAR.md).

## Privacidade

O número de título de mesário **nunca** é publicado: vira código por HMAC-SHA256 com uma chave local (`dados/chave-local.txt`, fora do git). Os logs baixados ficam em `dados/brutos/` (fora do git); o endereço e o sha256 de cada um estão em `dados/MANIFESTO.json` e `dados/MANIFESTO_ZIPS.json`. Os trechos do diário em `resultados/trechos_do_diario/` têm o número tarjado.

A análise foi feita com a ajuda do Claude (Anthropic). Projeto anterior da série: [`investigacao-hipoteses-segundo-turno-2026`](https://github.com/Gabriel-Alexandre/investigacao-hipoteses-segundo-turno-2026) (rodada 6, H41: o mesmo mesário em 2 cidades, nos 8 pares dos reels de 23/11).
