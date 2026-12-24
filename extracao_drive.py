from pathlib import Path
import gdown

# Configurações
FOLDER_URL = "https://drive.google.com/drive/folders/1bAAlNtyxDGSo2N9jSsRPKvG7r9GYGCOx"
PASTA_DESTINO = Path("./dados_brutos")


def baixar_csvs_da_pasta(url: str, destino: Path) -> list[Path]:
    destino.mkdir(parents=True, exist_ok=True)

    # Baixa todos os arquivos da pasta pública
    arquivos_baixados = gdown.download_folder(
        url=url,
        output=str(destino),
        quiet=False,
        use_cookies=False,
    )

    if not arquivos_baixados:
        raise RuntimeError(
            "Nenhum arquivo foi baixado. Verifique se a pasta está pública."
        )

    csvs = []
    for caminho_str in arquivos_baixados:
        caminho = Path(caminho_str)
        if caminho.suffix.lower() == ".csv":
            csvs.append(caminho)
        elif caminho.is_file():
            # Remove arquivos baixados que não sejam CSV
            caminho.unlink()

    return csvs


if __name__ == "__main__":
    arquivos_csv = baixar_csvs_da_pasta(FOLDER_URL, PASTA_DESTINO)
    print(f"\nTotal de CSVs capturados: {len(arquivos_csv)}")
    for arquivo in arquivos_csv:
        print(f" - {arquivo}")
