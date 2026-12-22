from app.models.board import Board


# GET /boards/:board_id/
def test_get_all_boards(client, one_board):
    response = client.get("/boards")

    assert response.status_code == 200

    data = response.get_json()

    assert len(data) == 1
    assert data[0] == one_board.to_dict()


# POST /boards/
def test_create_board(client):
    board_data = {
        "title": "Board Title",
        "owner": "Board Owner"
    }

    response = client.post("/boards", json=board_data)

    assert response.status_code == 201
    data = response.get_json()

    assert data["title"] == "Board Title"
    assert data["owner"] == "Board Owner"
    assert Board.query.count() == 1


# GET /boards/:board_id
def test_get_board(client, one_board):
    response = client.get(f"/boards/{one_board.board_id}")

    assert response.status_code == 200
    assert response.get_json() == one_board.to_dict()


# GET /boards/:board_id (invalid ID)
def test_get_invalid_board(client):
    response = client.get("/boards/9999")

    assert response.status_code == 404