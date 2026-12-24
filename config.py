import os
from pathlib import Path 
from dotenv import load_dotenv

RAIZ = Path(__file__).resolve().parent
load_dotenv(RAIZ / ".env")

DIR_BRUTOS = Path(os.getenv("DIR_BRUTOS", RAIZ / "dados_brutos"))
DIR_TRATADOS = RAIZ / "dados_tratados"
DIR_LOGS = RAIZ / "logs"
ARQUIVO_SQL = RAIZ / "criar_banco.sql"
HASH_SALT = os.getenv("HASH_SALT", "pncp")
ARQUIVOS = ("compras": "compras.csv", "itens": "itens.csv", "resultados": "resultados.csv")