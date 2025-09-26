from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager


db = SQLAlchemy()
login_manager = LoginManager()


def create_app() -> Flask:
    app = Flask(__name__, instance_relative_config=True)
    # Load instance config from instance/config.py
    app.config.from_pyfile('config.py', silent=False)

    db.init_app(app)
    login_manager.init_app(app)
    login_manager.login_view = 'auth.login'

    from app.routes.admin import admin_bp
    from app.routes.user import user_bp
    from app.auth import auth

    app.register_blueprint(admin_bp)
    app.register_blueprint(user_bp)
    app.register_blueprint(auth)

    with app.app_context():
        from app import models  # noqa: F401

        @login_manager.user_loader
        def load_user(user_id: str):
            from app.models import DisplacementUser
            return DisplacementUser.query.get(int(user_id))
        db.create_all()

    return app


