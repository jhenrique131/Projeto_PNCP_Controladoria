#Leitura dos arquivos CSVs brutos
import hashlib
import json
import re
import unicodedata
from datetime import datetime
import pandas as pd
import config

def normalizar_nome_coluna(nome):
    sem_acento = unicodedata.normalize("NFKD", str(nome)).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]", "", sem_acento.lower())

def _detectar_separador(caminho, encoding):
    with open(caminho, encoding=encoding, errors="replace") as f:
        cabecalho = f.readline()
    candidatos = {sep: cabecalho.count(sep) for sep in [";",",","\t","|"]}
    return max(candidatos, key=candidatos.get)

def ler_csv(caminho):
    #Le o CSV como texto puro (dtype=str), tentando UTF-8 e depois Latin-1.
    #Nada e convertido aqui: a conversao de tipos e responsabilidade da limpeza.
    ultimo_erro = None
    for encoding in ("utf-8-sig", "cp1252", "latin-1"):
        try:
            sep = _detectar_separador(caminho, encoding)
            df = pd.read_csv(caminho, dtype=str, sep=sep, encoding=encoding,
                                keep_default_na=False, on_bad_lines="warn")
            print(f"lido {caminho.name}: {len(df):,} linhas, sep={sep!r}, encoding={encoding}")
            return df
        except UnicodeDecodeError as e:
            ultimo_erro = e
    raise ultimo_erro

