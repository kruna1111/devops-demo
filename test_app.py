from app import app

def test_health():
    client = app.test_client()
    r = client.get("/health")
    assert r.status_code == 200
    assert r.get_json()["status"] == "ok"

def test_home():
    client = app.test_client()
    assert b"CI/CD Pipeline Demo" in client.get("/").data
