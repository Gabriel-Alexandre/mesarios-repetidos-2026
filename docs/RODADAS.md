# Rodadas

Sem pré-registro (o padrão iterativo dos projetos do canal): cada pedido do autor é uma rodada, registrada aqui.

## Rodada 1 · 02/12/2026

**O pedido:** o vídeo longo 35 da série Investigação Aberta, sobre o reel do Felipe Cecílio (Instagram, 01/12/2026, 24.374 curtidas e 2.024 comentários em 02/12), que diz que houve 11.585 IDs de mesário repetidos, que isso nunca aconteceu, que eles valem 4,39 milhões de votos, que o número de mesários aumentou, que o erro de digitação daria título inexistente e que a eleição tem de ser anulada.

**O que foi feito:**

| Passo | O quê |
|---|---|
| a fonte do número | o levantamento da Arvor Intelligence (23/11, atualizado em 25/11), com os CSV, o resumo e o relatório baixados com sha256 (`dados/MANIFESTO.json`) |
| o histórico | os arquivos de urna por estado do CDN do TSE de 2022 e 2026, os 2 turnos, de Acre, Amapá, Roraima e Distrito Federal (16 arquivos, ~9,2 GB, `dados/MANIFESTO_ZIPS.json`), escolhidos pelo tamanho (os 3 menores e um grande e urbano); o log de cada seção, só as linhas do dia da eleição |
| ⚠️ o que quase errou a conta | o log do 2º turno traz o dia do 1º junto (a mesma urna): a 1ª passada contou 120 números repetidos no Acre no 2º turno, contra 27 da Arvor; com o filtro do dia, 27 |
| o voto | as seções da Arvor contra as outras seções do mesmo local de votação, com o boletim de cada seção e o local de votação dos projetos anteriores do canal |
| o erro de digitação | a regra dos dígitos do título (módulo 11, Res. TSE 23.659/2021, art. 36, e a particularidade de SP e MG) simulada em 400 mil títulos |
| os casos | 32 logs baixados de novo do TSE: os 7 números em estados diferentes, os 4 pares com eleitor liberado nas 2 pontas e as 10 seções da zona 254 de São Paulo |
| a validação | 15 de 15 (`resultados/VALIDACAO.json`) |

**O resultado:** `RELATORIO.md`. Em uma linha: a repetição existe e é do tamanho que a Arvor contou, já existia em 2022 na mesma ordem (447 casos em 2022 e 480 em 2026 nos 4 estados), 95% é na mesma escola, o voto dessas seções é quase igual ao das vizinhas, e anular todas no 2º turno muda 2,0% da diferença. Abertos: 4 pares de cidades com eleitor liberado nas 2 pontas e a zona 254 de São Paulo.

**Diferenças que ficaram:** o Amapá no 1º turno (98 aqui, 93 na Arvor; a causa não foi achada; as outras 7 contagens são iguais).
