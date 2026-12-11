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

# ---------------------------------------------------------------------------
# Mapeamento: nome padronizado -> nomes possiveis no CSV bruto.
# A comparacao ignora maiusculas, acentos e pontuacao (orgaoEntidade.cnpj ==
# orgaoentidade_cnpj). Se o CSV real usar outro nome, basta incluir aqui.
# ---------------------------------------------------------------------------
ALIASES = {
    "compras": {
        "numero_controle": ["numeroControlePNCP", "numeroControlePncpCompra", "numero_controle"],
        "ano_compra": ["anoCompra", "ano"],
        "modalidade_id": ["modalidadeId", "codigoModalidade", "modalidade_id"],
        "modalidade_nome": ["modalidadeNome", "modalidade"],
        "orgao_cnpj": ["orgaoEntidade_cnpj", "cnpjOrgao", "orgao_cnpj", "cnpj_orgao", "cnpj"],
        "orgao_razao_social": ["orgaoEntidade_razaoSocial", "razaoSocial", "nomeOrgao", "orgao_nome", "orgao"],
        "esfera": ["orgaoEntidade_esferaId", "esferaId", "esfera"],
        "uf": ["unidadeOrgao_ufSigla", "ufSigla", "uf"],
        "municipio": ["unidadeOrgao_municipioNome", "municipioNome", "municipio"],
        "codigo_ibge": ["unidadeOrgao_codigoIbge", "codigoIbge", "codigo_ibge"],
        "valor_estimado_compra": ["valorTotalEstimado"],
        "valor_homologado_compra": ["valorTotalHomologado"],
        "data_publicacao": ["dataPublicacaoPncp", "dataPublicacao"],
        "situacao_compra": ["situacaoCompraNome", "situacaoCompra"],
        "objeto": ["objetoCompra", "objeto"],
    },
    "itens": {
        "numero_controle": ["numeroControlePNCP", "numeroControlePncpCompra", "numero_controle"],
        "numero_item": ["numeroItem", "numero_item"],
        "descricao": ["descricao", "descricaoItem"],
        "material_ou_servico": ["materialOuServico", "materialOuServicoNome"],
        "quantidade": ["quantidade"],
        "unidade_medida": ["unidadeMedida", "unidade_medida"],
        "valor_unitario_estimado": ["valorUnitarioEstimado"],
        "valor_total_estimado": ["valorTotal", "valorTotalEstimado"],
        "situacao_item": ["situacaoCompraItemNome", "situacaoCompraItem", "situacaoItem"],
        "codigo_catalogo": ["codigoCatalogo", "catalogoCodigoItem", "codigoItemCatalogo"],
        "tem_resultado": ["temResultado"],
    },
    "resultados": {
        "numero_controle": ["numeroControlePNCP", "numeroControlePncpCompra", "numero_controle"],
        "numero_item": ["numeroItem", "numeroItemCompra", "numero_item"],
        "ni_fornecedor": ["niFornecedor", "cnpjFornecedor", "cpfCnpjFornecedor", "ni_fornecedor"],
        "tipo_pessoa": ["tipoPessoa", "tipoPessoaNome"],
        "nome_fornecedor": ["nomeRazaoSocialFornecedor", "razaoSocialFornecedor", "nomeFornecedor"],
        "quantidade_homologada": ["quantidadeHomologada"],
        "valor_unitario_homologado": ["valorUnitarioHomologado"],
        "valor_total_homologado": ["valorTotalHomologado"],
        "percentual_desconto": ["percentualDesconto"],
        "data_resultado": ["dataResultado", "dataInclusao"],
        "situacao_resultado": ["situacaoCompraItemResultadoNome", "situacaoCompraItemResultado", "situacao"],
    },
}# Colunas sem as quais o arquivo nao pode ser processado.
OBRIGATORIAS = {
    "compras": ["numero_controle"],
    "itens": ["numero_controle", "numero_item"],
    "resultados": ["numero_controle", "numero_item", "ni_fornecedor"],
}

# ---------------------------------------------------------------------------
# Regras de negocio (ajustaveis)
# ---------------------------------------------------------------------------
# Trechos (sem acento, minusculos) que invalidam um resultado/item.
STATUS_INVALIDOS = ["cancel", "anulad", "revogad", "desert", "fracassad"]

# Faixas de valor total (R$) para o perfil de gasto: limite superior -> rotulo.
FAIXAS_PERFIL = [
    (10_000, "BAIXO"),
    (100_000, "MEDIO"),
    (1_000_000, "ALTO"),
    (float("inf"), "MUITO_ALTO"),
]

# Tolerancia para considerar divergente o valor total informado vs. calculado.
TOLERANCIA_DIVERGENCIA = 0.01  # 1 %

# Modalidades padrao do PNCP (para completar id a partir do nome).
MODALIDADES_PNCP = {
    1: "LEILAO ELETRONICO", 2: "DIALOGO COMPETITIVO", 3: "CONCURSO",
    4: "CONCORRENCIA ELETRONICA", 5: "CONCORRENCIA PRESENCIAL",
    6: "PREGAO ELETRONICO", 7: "PREGAO PRESENCIAL", 8: "DISPENSA",
    9: "INEXIGIBILIDADE", 10: "MANIFESTACAO DE INTERESSE",
    11: "PRE-QUALIFICACAO", 12: "CREDENCIAMENTO", 13: "LEILAO PRESENCIAL",
}

