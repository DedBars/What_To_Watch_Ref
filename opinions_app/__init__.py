from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate


app = Flask(__name__)

from settings import Config

app.config.from_object(Config)

db = SQLAlchemy(app)

migrate = Migrate(app, db)

from . import views, models, forms, error_handlers, cli_commands
