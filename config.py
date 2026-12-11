import os
from pathlib import Path
from dotenv import load_dotenv

RAIZ = Path(__file__).resolve().parents
load_dotenv(RAIZ / ".env")

DIR_BRUTOS = Path(os.getenv("DIR_BRUTOS", RAIZ / "dados_brutos"))
DIR_TRATADOS = RAIZ / "dados_tratados"
DIR_LOGS = RAIZ / "logs"
ARQUIVO_SQL = RAIZ / "criar_banco.sql"
ARQUIVO_VALIDACAO = RAIZ / "sql" / "validacao.sql"

ARQUIVOS = {
    "compras": "compras.csv",
    "itens": "itens.csv",
    "resultados": "resultados.csv"
}

HASH_SALT = os.getenv("HASH_SALT", "pncp")
