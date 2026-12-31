"""Tests aux limites du contrat d'entrée (TP4, étape B)."""
import json
from pathlib import Path

import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

MODELE = Path(__file__).resolve().parents[1] / "models" / "sentiment.joblib"
pytestmark = pytest.mark.skipif(not MODELE.exists(), reason="modèle absent : python src/train.py")
ETIQUETTES = {"POSITIVE", "NEGATIVE", "INDETERMINE"}
BLANCS = " \t\n\r\x1f\u00a0\u2003\u3000"


@pytest.fixture(scope="module")
def client():
    from fastapi.testclient import TestClient

    from api.main import app

    with TestClient(app) as c:
        yield c


def en_json(valeur: object) -> bytes:
    return json.dumps(valeur).encode("utf-8")


def envoyer(client, corps: bytes):
    return client.post("/predict", content=corps, headers={"Content-Type": "application/json"})


def forme_standard(reponse) -> bool:
    detail = reponse.json()["detail"]
    return isinstance(detail, list) and all({"loc", "msg", "type"} <= set(e) for e in detail)


CAS = [
    pytest.param(en_json({"text": ""}), 422, id="texte-vide"),
    pytest.param(en_json({"text": "   "}), 422, id="espaces"),
    pytest.param(en_json({"text": "\x1f"}), 422, id="separateur-invisible"),
    pytest.param(en_json({"text": "a"}), 200, id="un-caractere"),
    pytest.param(en_json({"text": "a" * 2000}), 200, id="2000-caracteres"),
    pytest.param(en_json({"text": "a" * 2001}), 422, id="2001-caracteres"),
    pytest.param(en_json({}), 422, id="champ-absent"),
    pytest.param(en_json({"text": 42}), 422, id="nombre"),
    pytest.param(b"pas du json", 422, id="pas-du-json"),
]


@pytest.mark.parametrize("corps, code_attendu", CAS)
def test_frontieres_du_contrat(client, corps, code_attendu):
    reponse = envoyer(client, corps)
    assert reponse.status_code == code_attendu
    if code_attendu == 422:
        assert forme_standard(reponse), reponse.json()


@settings(deadline=None)
@given(st.text(min_size=1, max_size=2000).filter(lambda t: t.strip()))
def test_tout_texte_valide_recoit_200(client, texte):
    reponse = envoyer(client, en_json({"text": texte}))
    assert reponse.status_code == 200
    assert reponse.json()["label"] in ETIQUETTES
    assert 0 <= reponse.json()["score"] <= 1


@settings(deadline=None)
@given(st.text(alphabet=BLANCS, min_size=1, max_size=2000))
def test_tout_texte_blanc_recoit_422(client, texte):
    reponse = envoyer(client, en_json({"text": texte}))
    assert reponse.status_code == 422
    assert forme_standard(reponse), reponse.json()
