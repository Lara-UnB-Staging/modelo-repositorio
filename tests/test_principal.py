from pathlib import Path

from src.principal import carregar


def test_carrega_exemplo():
    config = carregar(Path(__file__).parent.parent / "config" / "config.example.yaml")
    assert config["taxa_hz"] == 100
