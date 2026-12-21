from app.db import db
from app.models.board import Board
from app.models.card import Card


def test_to_dict():
    board = Board(
        board_id=1,
        title="Board Title",
        owner="Board Owner"
    )

    expected_dict = {
        "board_id": 1,
        "title": "Board Title",
        "owner": "Board Owner",
    }

    assert board.to_dict() == expected_dict


def test_board_cards_relationship(one_board):
    card = Card(
        message="Keep going!",
        board_id=one_board.board_id
    )

    db.session.add(card)
    db.session.commit()

    assert card in one_board.cards

def test_board_deletion_also_deletes_cards(one_board):
    card = Card(
        message="Keep going!",
        board_id=one_board.board_id
    )

    db.session.add(card)
    db.session.commit()

    card_id = card.card_id
    board_id = one_board.board_id

    db.session.delete(one_board)
    db.session.commit()

    assert db.session.get(Board, board_id) is None
    assert db.session.get(Card, card_id) is None