# Os 11.585 números de mesário repetidos: o relatório

**Rodada 1, 02/12/2026.** Gerado por `ferramentas/gerar_relatorio.py` a partir de `resultados/RESUMO.json`. Validação: **15 de 15** (`resultados/VALIDACAO.json`).

## O que este projeto não consegue dizer (leia antes)

| Limite | Por quê |
|---|---|
| quem estava fisicamente em cada mesa | o diário da urna guarda o número digitado e a digital; o nome de quem trabalhou está na ata e no boletim de identificação do mesário, que não são públicos |
| o histórico do país inteiro | 2022 foi medido em 4 estados (Acre, Amapá, Roraima e Distrito Federal, 11.880 seções por turno), com a mesma régua de 2026; os outros estados ficam para uma próxima rodada |
| a contagem nacional de 2026 | é da Arvor Intelligence; aqui ela foi refeita por inteiro nos mesmos 4 estados (igual em 7 de 8 contagens, 5 a mais no Amapá no 1º turno) e nos casos que mais chamaram atenção |
| a causa de cada caso aberto | o dado público mostra o que a urna anotou, não por que alguém digitou aquele número |

## A resposta curta

A repetição existe e é do tamanho que a Arvor contou. Ela já existia em 2022, na mesma proporção, nos 4 estados medidos. 94,9% dos casos são na mesma escola, e cerca de metade aparece só no fim do dia, que é quando um mesário registra presença na urna de outra seção para fechá-la. As seções com número repetido votaram quase igual às vizinhas. E anular todas elas no 2º turno mudaria 2,0% da diferença. Ficam abertos 4 pares de cidades em que o número liberou eleitor nas 2 pontas e o caso da zona 254 de São Paulo, que só a ata e a digital fecham.

## As afirmações do reel, uma por uma

O reel é do Felipe Cecílio (Instagram, 01/12/2026, *"As eleições devem ser anuladas imediatamente!"*). O número dele vem do levantamento da Arvor Intelligence (*Mesários e urnas em mais de uma seção*, 23/11, atualizado em 25/11).

| # | O reel diz | Veredito | O que o dado mostra |
|---|---|---|---|
| 1 | *"11.585 IDs de mesários repetidos"* | ✅ **certo** | é a conta da Arvor Intelligence (7.092 no 1º turno e 4.774 no 2º, 11.585 números diferentes); refeita aqui em 4 estados, igual em 7 de 8 contagens e com 5 a mais no Amapá no 1º turno |
| 2 | *"no Brasil não existe nenhum histórico de IDs repetidos"* | ❌ **desmentida** | nos 4 estados medidos com a mesma régua, 2022 teve 447 números repetidos e 2026 teve 480; no 1º turno, 331 em 2022 e 311 em 2026 |
| 3 | *"esses IDs corresponderiam a 4.390.000 votos"* | ⚠️ **o número existe, a leitura não** | é a soma de todos os votos das seções com repetição nos 2 turnos (2.791.092 + 1.602.448), o que conta o mesmo eleitor 2 vezes; e essas seções votaram quase igual às outras da mesma escola (0,07 e 0,14 ponto para o Lula) |
| 4 | *"tiveram que aumentar o número de mesários"* | ❌ **desmentida** | nos 4 estados, a média de mesários por seção foi de 4,09 para 4,04 no 1º turno e de 4,06 para 4,01 no 2º |
| 5 | *"o erro de digitação daria título que não existe"* | ❌ **em parte** | a urna recusa quase todo erro (722.022 títulos recusados no registro de mesário no 1º turno), mas 1 em 74 passa (1,33% na simulação daqui, 1,35% na da Arvor); e 94,9% dos casos nem são de longe, são na mesma escola |
| 6 | *"foi um roubo"*, *"as eleições devem ser anuladas"* | ❌ **não sustentada** | anular as 6.035 seções do 2º turno com número repetido tira 89.839 votos de uma diferença de 4.430.099 (2,0%); contar como falso todo eleitor que um número repetido liberou tira 5.460 (0,12%) |

## O que o dado público não fecha

| Caso | O que o diário mostra | O que fecharia |
|---|---|---|
| 4 pares de cidades em que o mesmo número liberou eleitor nas 2 pontas | Itanhaém e Peruíbe (27,7 km), Palmas e Porto Nacional, Campo Largo e Lapa, Birigui e Mauá; em Itanhaém e Peruíbe, 12 e 4 eleitores liberados em horários que se cruzam; em 2 dos 4 a urna anotou que o número é de um eleitor da própria seção numa das pontas (a digital conferida com o cadastro), e na outra só guardou a digital de quem digitou | a ata e o boletim de identificação do mesário das 8 seções, e a comparação da digital guardada com o cadastro (o TSE tem as duas) |
| São Paulo, zona 254 | o mesmo número registrado em 10 seções de 10 locais entre 17h01 e 17h12 do 1º turno, sem liberar nenhum eleitor (o registro de quem fecha a urna) | a ata das 10 seções e a orientação que a zona deu aos mesários no fechamento |
| os 7 números em estados diferentes | em nenhum o número liberou eleitor nas 2 pontas (4 numa ponta só, 3 em nenhuma); a Arvor não achou o título que a pessoa queria digitar | o boletim de identificação do mesário das 14 seções |

## Os testes

### 1. O histórico: 2022 contra 2026, nos mesmos 4 estados

Os arquivos de urna por estado do CDN do TSE (2022 e 2026, os 2 turnos), o log de cada seção, só as linhas do dia da eleição (o log do 2º turno traz o 1º junto), o evento *"Mesário N registrado"*.

| Ano | Turno | Seções | Números registrados | Repetidos | Por mil seções | Só no fim do dia numa das seções | Mesários por seção | Títulos recusados por seção |
|---|---|---|---|---|---|---|---|---|
| 2022 | 1º | 11.880 | 48.238 | 331 | 27,9 | 45,6% | 4,09 | 0,89 |
| 2022 | 2º | 11.880 | 48.077 | 116 | 9,8 | 55,2% | 4,06 | 0,69 |
| 2026 | 1º | 12.672 | 50.922 | 311 | 24,5 | 47,6% | 4,04 | 1,22 |
| 2026 | 2º | 12.672 | 50.666 | 169 | 13,3 | 43,2% | 4,01 | 0,97 |

Ou seja, em 2022 já tinha número de mesário repetido, na mesma ordem de grandeza, e o número de mesários por seção não subiu. Tabela por estado em `resultados/HISTORICO_UF.json`; gráficos `g40` e `g41`.

### 2. O erro de digitação

O título tem 2 dígitos verificadores. Na simulação daqui (`ferramentas/teste_digitacao.py`, 400.000 títulos ao acaso), 1,33% das trocas de 1 algarismo e 1,23% das inversões de 2 vizinhos passam na conta; a Arvor achou 1,35% e 1,12%. No 1º turno a urna recusou 722.022 títulos no registro de mesário; se os erros que passam seguem a mesma taxa, uns 9.902 entraram como válidos, e uns 110 cairiam no número de outro mesário. Foram achados 23 números repetidos em cidades diferentes. Ou seja, o erro de digitação dá conta dos casos de longe; os 94,9% da mesma escola têm outra explicação (a mesma pessoa em 2 urnas do prédio). ⚠️ É ordem de grandeza: nem toda recusa é um erro de 1 algarismo (`g44`).

### 3. O voto

Cada seção com repetição contra as outras seções do mesmo local de votação (`ferramentas/teste_votos.py`):

| Turno | Seções com repetição comparadas | Escolas | Lula entre Lula e Flávio, com × sem | Diferença na mesma escola (intervalo de 95%) | Comparecimento |
|---|---|---|---|---|---|
| 1º | 10.054 | 4.532 | 48,01% × 46,98% | 0,07 ponto (-0,03 a 0,16) | 0,14 ponto |
| 2º | 5.522 | 2.511 | 52,27% × 51,70% | 0,14 ponto (0,03 a 0,27) | 0,03 ponto |

A diferença de 1,03 e 0,57 ponto entre o grupo inteiro e o controle vem de que escolas entram em cada grupo; dentro da mesma escola ela cai para décimos. No 2º turno o intervalo fica acima de zero: se todo esse décimo fosse voto posto, seriam uns 2.324 votos, contra a diferença de 4.430.099 (`g42`).

### 4. Os casos que mais chamaram atenção

Os logs de 32 seções baixados de novo do TSE (`ferramentas/conferir_casos.py`): os 7 números em estados diferentes estão nas 2 pontas, e nenhum liberou eleitor nas 2 (4 numa ponta só, 3 em nenhuma); os 4 pares com eleitor liberado nas 2 pontas conferem; o número de São Paulo está nas 10 seções, sem liberar eleitor. Eventos em `resultados/tabelas/casos_eventos.csv` (só códigos).

### 5. O pior caso

| Conta | Votos | Da diferença de 4.430.099 |
|---|---|---|
| anular as 6.035 seções do 2º turno com número repetido (Lula 820.082, Flávio 730.243) | 89.839 | 2,0% |
| todo eleitor liberado por número repetido no 2º turno, todo para o Lula | 5.460 | 0,12% |

A diferença é a soma dos boletins eletrônicos do 2º turno (as 70 seções sem boletim eletrônico somam 798 votos). `g43`.

## Fontes, validação e replicação

`docs/FONTES_DE_DADOS.md` · `resultados/VALIDACAO.json` · `docs/REPLICAR.md` · `docs/REVISAO_ADVERSARIAL.md` · `docs/RODADAS.md`. O número de mesário nunca é publicado: vira código por HMAC-SHA256 com uma chave local fora do git.
