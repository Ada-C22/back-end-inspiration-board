from app.db import db


class Card(db.Model):
    __tablename__ = "card"

    card_id = db.Column(db.Integer, primary_key=True)
    message = db.Column(db.String(40), nullable=False)
    likes_count = db.Column(db.Integer, default=0, nullable=False)
    image_url = db.Column(db.String, nullable=True)

    board_id = db.Column(
        db.Integer,
        db.ForeignKey("board.board_id"),
        nullable=False
    )

    board = db.relationship("Board", back_populates="cards")

    def to_dict(self):
        return {
            "card_id": self.card_id,
            "message": self.message,
            "likes_count": self.likes_count,
            "image_url": self.image_url,
            "board_id": self.board_id
        }