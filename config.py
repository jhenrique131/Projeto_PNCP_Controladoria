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
}
