import os
from pathlib import Path
from dotenv import load_dotenv
from extracao_drive import baixar_csvs_da_pasta

RAIZ = Path(__file__).resolve().parent
load_dotenv(RAIZ / ".env")

FOLDER_URL = os.getenv(
    "FOLDER_URL",
    "https://drive.google.com/drive/folders/1bAAlNtyxDGSo2N9jSsRPKvG7r9GYGCOx",
)
DIR_BRUTOS = Path(os.getenv("DIR_BRUTOS", RAIZ / "dados_brutos"))
DIR_TRATADOS = RAIZ / "dados_tratados"
DIR_LOGS = RAIZ / "logs"
ARQUIVO_SQL = RAIZ / "criar_banco.sql"
HASH_SALT = os.getenv("HASH_SALT", "pncp")

# Corrigido de () para {} para formar um dicionário válido
ARQUIVOS = {
    "compras": "compras.csv",
    "itens": "itens.csv",
    "resultados": "resultados.csv",
}

def executar_extracao_drive() -> list[Path]:
    """Baixa os CSVs do Google Drive diretamente para DIR_BRUTOS."""
    return baixar_csvs_da_pasta(FOLDER_URL, DIR_BRUTOS)

if __name__ == "__main__":
    arquivos_csv = executar_extracao_drive()
    print(f"\nTotal de CSVs capturados em {DIR_BRUTOS}: {len(arquivos_csv)}")
    for arquivo in arquivos_csv:
        print(f" - {arquivo.name}")


# Colunas esperadas em cada CSV bruto (nomes reais do PNCP/atividade).
COLUNAS = {
    "compras": [
        "numero_controle_pncp", "ano_compra", "sequencial_compra", "numero_compra", "processo",
        "objeto_compra", "srp", "cnpj_orgao", "razao_social_orgao", "poder_id", "esfera_id",
        "uf_sigla", "uf_nome", "municipio", "cod_ibge", "nome_unidade", "modalidade_id",
        "modalidade_nome", "modo_disputa", "situacao_compra", "valor_total_estimado",
        "valor_total_homologado", "data_publicacao", "data_abertura_proposta",
        "data_encerramento_proposta",
    ],
    "itens": [
        "numero_controle_pncp", "numero_item", "descricao", "material_ou_servico", "categoria_item",
        "quantidade", "unidade_medida", "valor_unitario_estimado", "valor_total_estimado",
        "sigiloso", "situacao_item", "tem_resultado", "catalogo_codigo_item", "criterio_julgamento",
    ],
    "resultados": [
        "numero_controle_pncp", "numero_item", "sequencial_resultado", "ordem_classificacao_srp",
        "ni_fornecedor", "tipo_pessoa", "nome_fornecedor", "porte", "quantidade_homologada",
        "valor_unitario_homologado", "valor_total_homologado", "data_resultado", "data_cancelamento",
    ],
}

# ---------------------------------------------------------------------------
# Regras de negocio (ajustaveis)
# ---------------------------------------------------------------------------
# Trechos (minusculos, sem acento) que invalidam um item ou uma compra.
STATUS_ITEM_INVALIDOS = ["anulad", "revogad", "cancelad", "desert", "fracassad"]
STATUS_COMPRA_INVALIDOS = ["anulad", "revogad", "cancelad"]

# Faixas de valor total (R$) do perfil de gasto: limite superior -> rotulo.
FAIXAS_PERFIL = [
    (10_000, "BAIXO"),
    (100_000, "MEDIO"),
    (1_000_000, "ALTO"),
    (float("inf"), "MUITO_ALTO"),
]

# Divergencia (relativa) entre total informado e quantidade x unitario recalculado.
TOLERANCIA_DIVERGENCIA = 0.01
# Preco atipico: razao entre unitario homologado e unitario estimado fora desta faixa.
RAZAO_PRECO_ATIPICO = (0.1, 10.0)
# Em credenciamento o valor estimado e apenas referencia/teto (sem disputa de preco): 2.864 dos 2.934
# precos fora da faixa e todos os valores de economia acima de R$ 10 bilhoes estavam nessa modalidade.
# Nela, economia / desconto / preco atipico nao sao calculados (ficam nulos).
MODALIDADES_SEM_PRECO_REFERENCIA = ["CREDENCIAMENTO"]
# Total (quantidade x unitario) abaixo disso e valor simbolico (ex.: R$ 0,0001) e nao entra na fato.
VALOR_TOTAL_MINIMO = 0.01

PODERES = {"E": "EXECUTIVO", "J": "JUDICIARIO", "L": "LEGISLATIVO"}
ESFERAS = {"F": "FEDERAL", "E": "ESTADUAL", "M": "MUNICIPAL", "D": "DISTRITAL"}

# Sinonimos de unidade de medida (apos remover acentos e caixa alta).
SINONIMOS_UNIDADE = {
    "UN": "UNIDADE", "UND": "UNIDADE", "UNID": "UNIDADE", "UNID.": "UNIDADE", "UNIDADES": "UNIDADE",
    "KG": "QUILOGRAMA", "KILOGRAMA": "QUILOGRAMA", "QUILO": "QUILOGRAMA",
    "M3": "METRO CUBICO", "M2": "METRO QUADRADO", "M": "METRO", "L": "LITRO", "LT": "LITRO",
    "CX": "CAIXA", "PCT": "PACOTE", "PC": "PECA", "SERV": "SERVICO",
}
