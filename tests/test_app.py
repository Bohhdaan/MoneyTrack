from app import create_app


def test_index_returns_placeholder():
    app = create_app({"TESTING": True})
    client = app.test_client()
    response = client.get("/")
    assert response.status_code == 200
    assert "MoneyTrack" in response.get_data(as_text=True)
