import pytest
import os

from app import create_app
from app.config.database import db


@pytest.fixture
def app():
    # Crear app de testing con sqlite en memoria
    # Setear variable de entorno antes de crear la app para que create_app use sqlite in-memory
    os.environ['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
    os.environ['FLASK_ENV'] = 'testing'

    app = create_app()

    # create_app ya inicializa la DB (init_db), así que sólo exponemos app
    with app.app_context():
        yield app


@pytest.fixture
def client(app):
    return app.test_client()
