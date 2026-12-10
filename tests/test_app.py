from app import app


def test_health():
    client = app.test_client()
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json == {"status": "healthy"}


def test_home():
    client = app.test_client()
    response = client.get("/")
    assert response.status_code == 200
    assert response.json["status"] == "online"


def test_info():
    client = app.test_client()
    response = client.get("/api/v1/info")
    assert response.status_code == 200


def test_simular_error():
    client = app.test_client()
    ok_resp = client.get("/api/v1/simular-error")
    assert ok_resp.status_code == 200

    err_resp = client.get("/api/v1/simular-error?fallar=true")
    assert err_resp.status_code == 500