# Como refazer tudo

Precisa de Python 3.11 (`pip install -r requirements.txt`), ~10 GB livres e os 2 projetos irmãos do canal clonados ao lado (`investigacao-segundo-turno-2026` e `investigacao-hipoteses-segundo-turno-2026`, para o boletim e o local de cada seção).

```
# 1. a Arvor (os arquivos listados em dados/MANIFESTO.json, em dados/brutos/arvor/, e o dados.zip extraído em dados/brutos/arvor/zip/)
# 2. os arquivos de urna por estado (um coletor só; ~9,2 GB)
python ferramentas/baixar_zips_uf.py AC AP RR DF
# 3. os testes
python ferramentas/contar_repeticoes_uf.py      # cria dados/chave-local.txt na 1ª vez
python ferramentas/teste_digitacao.py
python ferramentas/teste_votos.py
python ferramentas/conferir_casos.py
python ferramentas/teto.py
python ferramentas/trechos_do_diario.py
# 4. a validação, o resumo, o relatório e os gráficos
python ferramentas/validacao_independente.py
python ferramentas/resumo.py
python ferramentas/gerar_relatorio.py
python ferramentas/graficos.py
python ferramentas/manifesto.py
python ferramentas/conferir_linguagem.py
python -m pytest -q
```

⚠️ A chave HMAC é local: com outra chave, os códigos mudam (as contagens, não).
