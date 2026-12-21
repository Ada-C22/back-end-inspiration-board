
import pytest
from app.db import db
from app.models.card import Card


# GET /boards/:board_id/cards

def test_get_cards_empty_board(client, one_board):
    response = client.get(
        f"/boards/{one_board.board_id}/cards"
    )

    assert response.status_code == 200
    assert response.get_json() == []


def test_get_all_cards(client, one_board):
    card = Card(
        message="Keep going!",
        board_id=one_board.board_id
    )

    db.session.add(card)
    db.session.commit()

    response = client.get(
        f"/boards/{one_board.board_id}/cards"
    )

    assert response.status_code == 200

    data = response.get_json()

    assert len(data) == 1
    assert data[0] == card.to_dict()


def test_get_cards_invalid_board(client):
    response = client.get("/boards/9999/cards")

    assert response.status_code == 404


# POST /boards/:board_id/cards

def test_create_card(client, one_board):
    response = client.post(
        f"/boards/{one_board.board_id}/cards",
        json={"message": "Keep going!"}
    )

    assert response.status_code == 201

    data = response.get_json()

    assert data["message"] == "Keep going!"
    assert data["likes_count"] == 0
    assert data["image_url"] is None
    assert data["board_id"] == one_board.board_id
    assert data["card_id"] is not None

    card = db.session.get(Card, data["card_id"])

    assert card is not None
    assert card.message == "Keep going!"


def test_create_card_with_image(client, one_board):
    response = client.post(
        f"/boards/{one_board.board_id}/cards",
        json={
            "message": "Visit Japan!",
            "image_url": "https://example.com/japan.jpg"
        }
    )

    assert response.status_code == 201

    data = response.get_json()

    assert data["message"] == "Visit Japan!"
    assert data["image_url"] == "https://example.com/japan.jpg"


def test_create_card_missing_message(client, one_board):
    response = client.post(
        f"/boards/{one_board.board_id}/cards",
        json={}
    )

    assert response.status_code == 400
    assert response.get_json()["message"] == "Message is required"


@pytest.mark.parametrize("message", ["", "   ", 123, None])
def test_create_card_invalid_message(client, one_board, message):
    response = client.post(
        f"/boards/{one_board.board_id}/cards",
        json={"message": message}
    )

    assert response.status_code == 400


def test_create_card_message_too_long(client, one_board):
    response = client.post(
        f"/boards/{one_board.board_id}/cards",
        json={"message": "a" * 41}
    )

    assert response.status_code == 400
    assert response.get_json()["message"] == (
        "Message cannot exceed 40 characters"
    )


def test_create_card_max_message_length(client, one_board):
    response = client.post(
        f"/boards/{one_board.board_id}/cards",
        json={"message": "a" * 40}
    )

    assert response.status_code == 201


@pytest.mark.parametrize("image_url", ["", "   ", 123])
def test_create_card_invalid_image_url(client, one_board, image_url):
    response = client.post(
        f"/boards/{one_board.board_id}/cards",
        json={
            "message": "Keep going!",
            "image_url": image_url
        }
    )

    assert response.status_code == 400


def test_create_card_invalid_request_body(client, one_board):
    response = client.post(
        f"/boards/{one_board.board_id}/cards",
        json=[]
    )

    assert response.status_code == 400


def test_create_card_invalid_board(client):
    response = client.post(
        "/boards/9999/cards",
        json={"message": "Keep going!"}
    )

    assert response.status_code == 404


# PATCH /cards/:card_id/like

def test_like_card(client, one_board):
    card = Card(
        message="Keep going!",
        board_id=one_board.board_id
    )

    db.session.add(card)
    db.session.commit()

    response = client.patch(f"/cards/{card.card_id}/like")

    assert response.status_code == 200
    assert response.get_json()["likes_count"] == 1
    assert card.likes_count == 1


def test_like_card_multiple_times(client, one_board):
    card = Card(
        message="Keep going!",
        board_id=one_board.board_id
    )

    db.session.add(card)
    db.session.commit()

    client.patch(f"/cards/{card.card_id}/like")
    response = client.patch(f"/cards/{card.card_id}/like")

    assert response.status_code == 200
    assert response.get_json()["likes_count"] == 2


def test_like_invalid_card(client):
    response = client.patch("/cards/9999/like")

    assert response.status_code == 404


# DELETE /cards/:card_id

def test_delete_card(client, one_board):
    card = Card(
        message="Keep going!",
        board_id=one_board.board_id
    )

    db.session.add(card)
    db.session.commit()

    card_id = card.card_id

    response = client.delete(f"/cards/{card_id}")

    assert response.status_code == 204
    assert db.session.get(Card, card_id) is None


def test_delete_invalid_card(client):
    response = client.delete("/cards/9999")

    assert response.status_code == 404
