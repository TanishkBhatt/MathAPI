def test_home_success(client, api_base):
    resp = client.get(f"{api_base}/")
    assert resp.status_code == 200
    data = resp.json()
    assert data["success"] is True
    assert "message" in data
    assert "help" in data
    assert set(data["help"]) == {"get_started", "explore_routes", "explore_mathlabs"}
    assert "docs" in data
    assert "repo" in data
    assert "author" in data

# MathAPI - Version 1.0