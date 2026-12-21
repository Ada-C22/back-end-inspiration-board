from app.db import db
from app.models.board import Board
from flask import abort, make_response, Blueprint, request

board_bp = Blueprint("board_bp", __name__, url_prefix="/boards")

def validate_board(board_id):
        '''Validates a board_id within the
        db. If board doesn't exist, return 404. If board_id
        is invalid, return 400. Else, will return the
        specified board'''
        try:
            board_id = int(board_id)
        except:
            response = {"message": f"board {board_id} invalid"}
            abort(make_response(response, 400))

        query = db.select(Board).where(Board.board_id == board_id)
        board = db.session.scalar(query)

        if not board:
            response = {"message": f"board {board_id} not found."}
            abort(make_response(response, 404))

        return board

# POST
@board_bp.post("")
def create_board():
    request_body = request.get_json()

    if not request_body or not request_body.get("title") or not request_body.get("owner"):
        abort(make_response({"message": "Title and owner are required"}, 400))
        
    title = request_body["title"]
    owner = request_body["owner"]

    new_board = Board(title=title, owner=owner)
    db.session.add(new_board)
    db.session.commit()

    response = {
         "board_id": new_board.board_id,
         "title": new_board.title,
         "owner": new_board.owner,
    }
    return response, 201

# GET one board
@board_bp.get("/<board_id>")
def get_one_board(board_id):
    board = validate_board(board_id)

    return({
         "board_id": board.board_id,
         "title": board.title,
         "owner": board.owner,
    })


# GET all boards
@board_bp.get("")
def get_all_boards():
    query = db.select(Board).order_by(Board.board_id)
    boards = db.session.scalars(query).all()

    boards_response = []
    for board in boards:
        boards_response.append(
               {
                    "board_id": board.board_id,
                    "title": board.title,
                    "owner": board.owner,
               }
          )
    return boards_response

#Delete boards
@board_bp.delete("/<board_id>")
def delete_board(board_id):
    board = validate_board(board_id)

    db.session.delete(board)
    db.session.commit()

    return "", 204
