"""Configuración común de los tests."""

import pytest

from vhs import main


@pytest.fixture(autouse=True)
def _clave_de_traduccion_falsa(monkeypatch):
    # Los tests usan clientes OpenAI falsos, pero resolve_translation_model()
    # aborta si falta TRANSCRIPTION_API_KEY. Sin esto, el resultado dependía de
    # que la variable estuviera exportada en la máquina que lanza pytest.
    if not main.TRANSCRIPTION_API_KEY:
        monkeypatch.setattr(main, "TRANSCRIPTION_API_KEY", "clave-de-prueba")
