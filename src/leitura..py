import hashlib
import json
from datetime import datetime
import pandas as pd
import config

def _detectar_separador(caminho, encoding):
    with open(caminho, encoding=encoding, errors="replace") as f:
        cabecalho = f.readline()
    contagem = {sep:cabecalho.count(sep) for sep in [",", ";", "\t", "|"]}
    return max(contagem, key=contagem.get)

def ler_csv(caminho):
     """Le o CSV como texto puro (dtype=str): nada e convertido aqui, a conversao
    de tipos e responsabilidade da limpeza. Tenta UTF-8 e, se falhar, Latin-1."""
    ultimo_erro = None
    for encoding in ("utf-8-sig", "cp1252", "latin-1"):
        try:
            sep: _detectar_separador(caminho, encoding)
            df = pd.read_csv(caminho, dtype=str, sep=sep, encoding=encoding,
                            keep_default_na=False, on_bad_lines="warn")
            print(f"lido {caminho.name}: {len(df):,} linhas x {df.shape[1]} colunas"
                  f"(sep={sep!r}, encoding{encoding})")
            return df
        except UnicodeDecodeError as e:
            ultimo_erro = e
    raise ultimo_erro

