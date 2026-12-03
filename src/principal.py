import argparse
from pathlib import Path

import yaml


def carregar(caminho):
    with Path(caminho).open(encoding="utf-8") as arquivo:
        return yaml.safe_load(arquivo)


def main():
    parser = argparse.ArgumentParser(description="Exemplo de ponto de entrada do projeto.")
    parser.add_argument("--config", default="config/config.example.yaml")
    args = parser.parse_args()
    config = carregar(args.config)
    print(f"Lendo {config['porta']} a {config['taxa_hz']} Hz e publicando em {config['topico']}")


if __name__ == "__main__":
    main()
