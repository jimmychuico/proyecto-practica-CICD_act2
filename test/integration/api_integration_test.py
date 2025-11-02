# Esto prueba API + lógica interna
# Sin necesidad de servidor real, Rápido,  Profesional

import json
from app.api import api_application


def test_add_integration():
    client = api_application.test_client()
    response = client.get("/calc/add/10/5")

    assert response.status_code == 200
    assert response.data.decode() == "15"
    

def test_power_integration():
    client = api_application.test_client()
    response = client.get("/calc/power/2/4")

    assert response.status_code == 200
    assert response.data.decode() == "16"

def test_divide_integration():
    client = api_application.test_client()
    response = client.get("/calc/divide/10/2")

    assert response.status_code == 200
    assert response.data.decode() == "5.0"


def test_divide_by_zero_integration():
    client = api_application.test_client()
    response = client.get("/calc/divide/10/0")

    assert response.status_code == 400
    assert "Division por cero " in response.data.decode()


def test_sqrt_integration():
    client = api_application.test_client()
    response = client.get("/calc/sqrt/25")

    assert response.status_code == 200
    assert response.data.decode() == "5.0"

def test_log10_negative_integration():
    client = api_application.test_client()
    response = client.get("/calc/log10/-5")

    assert response.status_code == 400
    assert "Log10 solo es definido" in response.data.decode()

def test_multiply_permission_denied():
    client = api_application.test_client()
    response = client.get("/calc/multiply/5/5")
    # util.validate_permissions solo permite user1
    # Cuando se ejecuta desde API, user1 no se pasa → será false
    assert response.status_code == 400
    assert "no permissions" in response.data.decode().lower()