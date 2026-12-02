# Revisão adversarial (rodada 1)

Três leitores: quem desconfia de um resultado favorável à urna, quem desconfia de um resultado favorável à suspeita, e o auditor de método e linguagem. A objeção mais forte de cada um vira conta ou limite publicado.

## 1. Quem desconfia de um resultado favorável à urna

| Objeção | Resposta | Efeito |
|---|---|---|
| 4 estados não são o Brasil; os casos de longe estão em SP, RJ e BA | é verdade: o histórico de 2022 vale para os 4 estados medidos, e o relatório diz isso no topo | limite publicado; 2022 nos outros estados fica para uma próxima rodada |
| se a fraude pegasse a escola inteira, a seção vizinha não serve de controle | a conta do pior caso não depende do controle: anular todas as 6.035 seções do 2º turno muda 2,0% da diferença | a conclusão não muda |
| a Arvor é uma empresa privada, e o número é dela | a contagem foi refeita por inteiro em 4 estados (7 de 8 iguais) e nos 21 casos mais chamativos; os votos das seções batem no voto (2.791.092 e 1.602.448) | 15 de 15 na validação |
| os 4 pares com eleitor liberado nas 2 pontas mostram a mesma pessoa em 2 lugares | o diário mostra que, em cada urna, quem liberou os eleitores usou a mesma digital que marcou presença ali de manhã; numa das pontas a urna confere a digital com o cadastro; são 2 pessoas, uma delas com o número de outra | fica aberto como o que só a ata e a digital fecham |

## 2. Quem desconfia de um resultado favorável à suspeita

| Objeção | Resposta | Efeito |
|---|---|---|
| no 2º turno, o Lula tem 0,14 ponto a mais nas seções com repetição, com o intervalo acima de zero | é pequeno e pode vir do tipo de seção (quem tem mesário remanejado); como voto, são uns 2.324, 0,05% da diferença | publicado como está, com a conta |
| a zona 254 de São Paulo não tem explicação | não tem no dado público; o número não liberou nenhum eleitor, e apareceu no encerramento e no registro depois da votação | aberto, com quem pode fechar |

## 3. O auditor de método e de linguagem

| Objeção | Resposta | Efeito |
|---|---|---|
| a conta dos erros de digitação supõe que cada recusa é um erro de 1 algarismo | é ordem de grandeza, dita assim no relatório e no gráfico | aviso no relatório |
| o log do 2º turno traz o 1º junto | achado na 1ª passada (o Acre deu 120 em vez de 27) e corrigido com o filtro do dia | `docs/RODADAS.md` |
| o Amapá no 1º turno dá 98 aqui e 93 na Arvor | a diferença não foi explicada; está abaixo de 10% e não muda o histórico | dito no relatório e no ESTADO |
| linguagem | `conferir_linguagem.py`: LINGUAGEM OK (sem travessão, sem *"mentiu"*, sem número de título) | · |
