"""MoneyTrack - базова заготовка Flask-застосунку.

Реєстрація, вхід, фінансові операції, бюджет, графіки і звіти ще не реалізовані.
"""
import os

from flask import Flask


def create_app(test_config=None):
    app = Flask(__name__, instance_relative_config=True)
    app.config.from_mapping(
        SECRET_KEY=os.environ.get("SECRET_KEY", "dev"),
        DATABASE_URL=os.environ.get("DATABASE_URL", "sqlite:///moneytrack.db"),
    )
    if test_config:
        app.config.update(test_config)
    os.makedirs(app.instance_path, exist_ok=True)

    @app.route("/")
    def index():
        return "MoneyTrack: базова заготовка. Функції застосунку ще в розробці."

    return app
