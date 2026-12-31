"""Tests d'intégration : démarrage et pannes de l'API (TP4, étape D)."""
from pathlib import Path

import pytest

MODELE = Path(__file__).resolve().parents[1] / "models" / "sentiment.joblib"
pytestmark = pytest.mark.skipif(not MODELE.exists(), reason="modèle absent : python src/train.py")


@pytest.fixture
def app():
    from api.main import app

    return app


def test_demarrage_reel_charge_le_modele(app):
    from fastapi.testclient import TestClient

    with TestClient(app) as client:
        reponse = client.get("/health")
    assert reponse.status_code == 200
    assert "TP2" in reponse.json()["model"]


def test_modele_absent_refuse_de_demarrer(app, monkeypatch, tmp_path):
    from fastapi.testclient import TestClient

    import predict

    monkeypatch.setattr(predict, "MODELE", tmp_path / "absent.joblib")
    predict.charger_modele.cache_clear()
    try:
        with pytest.raises(FileNotFoundError):
            with TestClient(app):
                pass
    finally:
        predict.charger_modele.cache_clear()


def test_modele_non_charge_503(app, monkeypatch):
    from fastapi.testclient import TestClient

    with TestClient(app) as client:
        monkeypatch.setattr(app.state, "classifier", None)
        assert client.get("/health").status_code == 503
        assert client.post("/predict", json={"text": "bon produit"}).status_code == 503


@pytest.mark.parametrize("panne", [RuntimeError("bug interne"), ValueError("bug interne")])
def test_modele_en_panne_500(app, monkeypatch, panne):
    from fastapi.testclient import TestClient

    class EnPanne:
        model_name = "en panne"

        def predict(self, text):
            raise panne

    with TestClient(app) as client:
        monkeypatch.setattr(app.state, "classifier", EnPanne())
        reponse = client.post("/predict", json={"text": "bon produit"})
    assert reponse.status_code == 500
    assert "bug interne" not in reponse.text


def test_classes_inattendues_refuse_de_demarrer(monkeypatch):
    import api.model

    class AutreModele:
        classes_ = ["neutre", "positive"]

    monkeypatch.setattr(api.model, "charger_modele", lambda: AutreModele())
    with pytest.raises(RuntimeError, match="neutre"):
        api.model.load_model()
