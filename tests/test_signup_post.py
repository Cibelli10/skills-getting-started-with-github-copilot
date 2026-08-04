def test_signup_successfully_adds_participant(client):
    # Arrange
    email = "new.student@mergington.edu"
    endpoint = "/activities/Chess Club/signup"
    params = {"email": email}
    expected_message = {"message": f"Signed up {email} for Chess Club"}

    # Act
    response = client.post(endpoint, params=params)
    activities_response = client.get("/activities")
    participants = activities_response.json()["Chess Club"]["participants"]

    # Assert
    assert response.status_code == 200
    assert response.json() == expected_message
    assert email in participants


def test_signup_returns_404_for_unknown_activity(client):
    # Arrange
    endpoint = "/activities/Unknown Club/signup"
    params = {"email": "student@mergington.edu"}
    expected_detail = "Activity not found"

    # Act
    response = client.post(endpoint, params=params)

    # Assert
    assert response.status_code == 404
    assert response.json()["detail"] == expected_detail


def test_signup_returns_400_for_duplicate_participant(client):
    # Arrange
    duplicate_email = "michael@mergington.edu"
    endpoint = "/activities/Chess Club/signup"
    params = {"email": duplicate_email}
    expected_detail = "Student already signed up for this activity"

    # Act
    response = client.post(endpoint, params=params)

    # Assert
    assert response.status_code == 400
    assert response.json()["detail"] == expected_detail


def test_signup_returns_422_when_email_is_missing(client):
    # Arrange
    endpoint = "/activities/Chess Club/signup"

    # Act
    response = client.post(endpoint)

    # Assert
    assert response.status_code == 422
