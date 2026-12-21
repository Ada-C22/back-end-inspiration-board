
import pytest
from app import create_app
from app.db import db
from app.models.board import Board
from app.models.card import Card


@pytest.fixture
def app():
    app = create_app({
        "TESTING": True,
        "SQLALCHEMY_DATABASE_URI": "postgresql:///inspiration_board_test"
    })

    with app.app_context():
        db.create_all()

        yield app

        db.session.remove()
        db.drop_all()


@pytest.fixture
def client(app):
    return app.test_client()


@pytest.fixture
def one_board(app):
    board = Board(
        title="Travel Inspiration",
        owner="Youn"
    )

    db.session.add(board)
    db.session.commit()

    return board

