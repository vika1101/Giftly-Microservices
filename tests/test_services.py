
import requests

BASE_URL = "http://localhost"


def test_user_service_health():
    response = requests.get(f"{BASE_URL}:5001/health")
    assert response.status_code == 200


def test_gift_service_health():
    response = requests.get(f"{BASE_URL}:5002/health")
    assert response.status_code == 200


def test_recommendation_service_health():
    response = requests.get(f"{BASE_URL}:5003/health")
    assert response.status_code == 200


def test_get_gifts():
    response = requests.get(f"{BASE_URL}:5002/gifts")

    assert response.status_code == 200
    assert len(response.json()) >= 5


def test_recommendations():
    response = requests.get(
        f"{BASE_URL}:5003/recommendations"
    )

    assert response.status_code == 200
    assert "recommendations" in response.json()


def test_recommendations_by_category():
    response = requests.get(
        f"{BASE_URL}:5003/recommendations",
        params={"category": "Техніка"}
    )

    assert response.status_code == 200

    gifts = response.json()["recommendations"]

    assert all(
        gift["category"].lower() == "техніка"
        for gift in gifts
    )


def test_recommendations_by_price():
    response = requests.get(
        f"{BASE_URL}:5003/recommendations",
        params={"max_price": 700}
    )

    assert response.status_code == 200

    gifts = response.json()["recommendations"]

    assert all(gift["price"] <= 700 for gift in gifts)
