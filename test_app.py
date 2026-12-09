from app import app

def test_health():
    client = app.test_client()
    r = client.get("/health")
    assert r.status_code == 200
    assert r.get_json()["status"] == "ok"

def test_home():
    client = app.test_client()
    response = client.get("/")
    assert response.status_code == 200
    assert b"DevOps Lab" in response.data
    assert b"CI/CD Portfolio" in response.data
