from unittest.mock import patch

from src import data_manager


def test_no_guarda_cache_si_falla_la_descarga(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)

    with patch("src.data_manager.descargar_datos_nasa", return_value=[]):
        resultado = data_manager.obtener_exoplanetas()

    assert resultado == []
    assert not (tmp_path / "data" / "exoplanets_cache.json").exists()