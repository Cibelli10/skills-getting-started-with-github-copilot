def test_get_activities_returns_all_activities(client):
    # Arrange
    endpoint = "/activities"

    # Act
    response = client.get(endpoint)
    payload = response.json()

    # Assert
    assert response.status_code == 200
    assert isinstance(payload, dict)
    assert "Chess Club" in payload


def test_each_activity_has_expected_fields(client):
    # Arrange
    endpoint = "/activities"
    required_keys = {"description", "schedule", "max_participants", "participants"}

    # Act
    response = client.get(endpoint)
    payload = response.json()

    # Assert
    for activity_data in payload.values():
        assert required_keys.issubset(activity_data.keys())
        assert isinstance(activity_data["participants"], list)
