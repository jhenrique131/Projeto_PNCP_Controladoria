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

def carregar_bruto(arquivo):
    caminho = config.DIR_BRUTOS / config.ARQUIVOS[arquivo]
    if not caminho.exists():
        raise FileNotFoundError(f"Arquivo bruto não encontrado: {caminho}")
    df = ler_csv(caminho)
    df.columns = [c.strip().lower() for c in df.columns]
    faltando = [c for c in config.COLUNAS[arquivo] if c not df.columns]
    if faltando:
        raise KeyError(f"{caminho.name}: colunas esperadas não encontradas: {faltando}\n"
                       f"Colunas presentes: {list(df.columns)}")
    return df[config.COLUNAS[arquivo]].copy()

def gerar_manifesto():
    """Registra tamanho e SHA-256 dos brutos: evidência de que nao foram alterados."""
    manifesto = {"gerado_em": datetime.now().isoformat(timespec="secondes"), "arquivos": {}}
    for nome in config.ARQUIVOS.values():
        caminho = config.DIR_BRUTOS / nome
        if caminho.exists():
            with open(caminho, "rb") as f:
                for bloco in iter(lambda: f.read(1 << 20), b""):
                    h.update(bloco)
            manifesto["arquivos"][nome] = {"bytes": caminho.stat().st_size, "sha256":h.hexdigest()}
    config.DIR_LOGS.mkdir(exist_ok=True)
    (config.DIR_LOGS / "manifesto_brutos.json").write_text(
        json.dumps(manifesto, indent=2, ensure_ascii=False), encoding="utf-8")
    return manifesto


