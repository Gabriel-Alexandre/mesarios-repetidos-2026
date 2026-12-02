# Fontes de dados

| Fonte | O quê | Onde fica | Hash |
|---|---|---|---|
| Arvor Intelligence, *Mesários e urnas em mais de uma seção* (23/11/2026, atualizado em 25/11) | a lista dos 11.585 identificadores, as seções com os votos e o endereço de cada log, os pares de municípios, a conferência nos ZIPs do TSE, a simulação dos dígitos, o resumo e o relatório | `dados/brutos/arvor/` (fora do git) · página: https://brasil.arvor.co/auditoria_urnas_2026.html | `dados/MANIFESTO.json` |
| TSE, arquivos de urna por estado (BU, log e RDV), 2022 e 2026 | o log de cada seção de Acre, Amapá, Roraima e Distrito Federal, nos 2 turnos | `dados/brutos/tse/` (fora do git) · `https://cdn.tse.jus.br/estatistica/sead/eleicoes/eleicoes<ano>/arqurnatot/bu_imgbu_logjez_rdv_vscmr_<ano>_<t>t_<UF>.zip` | `dados/MANIFESTO_ZIPS.json` |
| TSE, arquivo por seção dos resultados de 2026 | o log das 32 seções dos casos | `dados/brutos/casos/logs.sqlite` (fora do git) · `resultados.tse.jus.br/oficial/ele2026/arquivo-urna/...` | `dados/MANIFESTO.json` |
| projeto `investigacao-segundo-turno-2026` (canal) | o boletim de cada seção dos 2 turnos (`t1_secoes.parquet`, `t2_secoes.parquet`) | lido no lugar, sem cópia | o manifesto de lá |
| projeto `investigacao-hipoteses-segundo-turno-2026` (canal) | o local de votação de cada seção (`local_votacao_2026.parquet`) | lido no lugar, sem cópia | o manifesto de lá |
| Justiça Eleitoral, checagem de 23/11/2026 (atualizada em 27/11) | a explicação do erro de digitação no registro de presença | https://www.justicaeleitoral.jus.br/fato-ou-boato/checagens/2026/repeticao-de-titulo-em-logs-de-urnas-nao-comprova-existencia-de-mesarios-virtuais | print no repositório de documentação do canal |
| Res. TSE 23.659/2021, art. 36 | a regra dos dígitos do título | tse.jus.br | · |
