from app.db import db
from app.models.card import Card
from app.models.board import Board
from flask import abort, make_response, Blueprint, request


card_bp = Blueprint("card_bp", __name__)



def validate_board(board_id):
    board = db.session.get(Board, board_id)

    if not board:
        response = {"message": f"Board {board_id} not found"}
        abort(make_response(response, 404))

    return board



def validate_card(card_id):
    card = db.session.get(Card, card_id)

    if not card:
        response = {"message": f"Card {card_id} not found"}
        abort(make_response(response, 404))

    return card



@card_bp.get("/boards/<int:board_id>/cards")
def get_all_cards(board_id):
    board = validate_board(board_id)

    cards_response = []

    for card in board.cards:
        cards_response.append(card.to_dict())

    return cards_response, 200



@card_bp.post("/boards/<int:board_id>/cards")
def create_card(board_id):
    board = validate_board(board_id)

    request_body = request.get_json(silent=True)

    if not isinstance(request_body, dict):
        abort(make_response({
            "message": "Invalid request body"
        }, 400))

    message = request_body.get("message")
    image_url = request_body.get("image_url")

    if not isinstance(message, str) or not message.strip():
        abort(make_response({
            "message": "Message is required"
        }, 400))

    if len(message) > 40:
        abort(make_response({
            "message": "Message cannot exceed 40 characters"
        }, 400))

    if image_url is not None:
        if not isinstance(image_url, str) or not image_url.strip():
            abort(make_response({
                "message": "Invalid image URL"
            }, 400))


    new_card = Card(
        message=message,
        image_url=image_url,
        board_id=board.board_id
    )

    db.session.add(new_card)
    db.session.commit()

    return new_card.to_dict(), 201



@card_bp.delete("/cards/<int:card_id>")
def delete_card(card_id):
    card = validate_card(card_id)

    db.session.delete(card)
    db.session.commit()

    return "", 204



@card_bp.patch("/cards/<int:card_id>/like")
def like_card(card_id):
    card = validate_card(card_id)

    card.likes_count += 1

    db.session.commit()

    return card.to_dict(), 200