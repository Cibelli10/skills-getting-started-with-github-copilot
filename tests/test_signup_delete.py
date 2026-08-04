def test_unregister_successfully_removes_participant(client):
    # Arrange
    email = "michael@mergington.edu"
    endpoint = "/activities/Chess Club/signup"
    params = {"email": email}
    expected_message = {"message": f"Unregistered {email} from Chess Club"}

    # Act
    response = client.delete(endpoint, params=params)
    activities_response = client.get("/activities")
    participants = activities_response.json()["Chess Club"]["participants"]

    # Assert
    assert response.status_code == 200
    assert response.json() == expected_message
    assert email not in participants


def test_unregister_returns_404_for_unknown_activity(client):
    # Arrange
    endpoint = "/activities/Unknown Club/signup"
    params = {"email": "student@mergington.edu"}
    expected_detail = "Activity not found"

    # Act
    response = client.delete(endpoint, params=params)

    # Assert
    assert response.status_code == 404
    assert response.json()["detail"] == expected_detail


def test_unregister_returns_404_for_missing_participant(client):
    # Arrange
    endpoint = "/activities/Chess Club/signup"
    params = {"email": "not.enrolled@mergington.edu"}
    expected_detail = "Student not found in this activity"

    # Act
    response = client.delete(endpoint, params=params)

    # Assert
    assert response.status_code == 404
    assert response.json()["detail"] == expected_detail


def test_unregister_returns_422_when_email_is_missing(client):
    # Arrange
    endpoint = "/activities/Chess Club/signup"

    # Act
    response = client.delete(endpoint)

    # Assert
    assert response.status_code == 422
