
from app.db import db
from app.models.card import Card


def test_to_dict():
    card = Card(
        message="Keep going!",
        likes_count=0,
        board_id=1
    )

    expected_dict = {
        "card_id": None,
        "message": "Keep going!",
        "likes_count": 0,
        "image_url": None,
        "board_id": 1
    }

    assert card.to_dict() == expected_dict


def test_to_dict_with_image():
    card = Card(
        message="Visit Japan!",
        likes_count=0,
        image_url="https://example.com/japan.jpg",
        board_id=1
    )

    expected_dict = {
        "card_id": None,
        "message": "Visit Japan!",
        "likes_count": 0,
        "image_url": "https://example.com/japan.jpg",
        "board_id": 1
    }

    assert card.to_dict() == expected_dict


def test_default_likes_count(one_board):
    card = Card(
        message="Keep going!",
        board_id=one_board.board_id
    )

    db.session.add(card)
    db.session.commit()

    assert card.likes_count == 0


def test_default_image_url(one_board):
    card = Card(
        message="Keep going!",
        board_id=one_board.board_id
    )

    db.session.add(card)
    db.session.commit()

    assert card.image_url is None


def test_card_board_relationship(one_board):
    card = Card(
        message="Keep going!",
        board_id=one_board.board_id
    )

    db.session.add(card)
    db.session.commit()

    assert card.board == one_board
    assert card in one_board.cards
