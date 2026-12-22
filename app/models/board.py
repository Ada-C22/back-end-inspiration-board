from app.db import db

class Board(db.Model):
    __tablename__ = "board"

    board_id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String)
    owner = db.Column(db.String)


    cards = db.relationship(
        "Card",
        back_populates="board",
        cascade="all, delete-orphan"
    )

    def to_dict(self):
        return {
            "board_id": self.board_id,
            "title": self.title,
            "owner": self.owner
        }