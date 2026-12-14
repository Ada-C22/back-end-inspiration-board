from flask import Flask
from flask_cors import CORS
from dotenv import load_dotenv
import os

from app.db import db, migrate
from app.models.board import Board
from app.models.card import Card


def create_app(config=None):
    load_dotenv()

    app = Flask(__name__)

    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get('SQLALCHEMY_DATABASE_URI')

    if config:
        app.config.update(config)

    db.init_app(app)
    app.register_blueprint(card_bp) 
    app.register_blueprint(board_bp)
    migrate.init_app(app, db)

    CORS(app)

    return app