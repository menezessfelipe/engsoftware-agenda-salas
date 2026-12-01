"""Agenda de Salas e Equipamentos – CEUB (Projeto Integrador, Eng. de Software 2026/2)."""
from flask import Flask

from .db import init_db
from .routes import bp


def create_app(db_path: str = "agenda.db") -> Flask:
    app = Flask(__name__)
    app.config["DB_PATH"] = db_path
    app.config["SECRET_KEY"] = "troque-em-producao"
    init_db(db_path)
    app.register_blueprint(bp)
    return app
