from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from .config import Config
from flask_login import LoginManager, login_manager

db = SQLAlchemy()
login_manager = LoginManager()

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    db.init_app(app)
    login_manager.init_app(app)
    login_manager.login_view = "auth.login"

    from app import auth, routers
    app.register_blueprint(auth.bp)
    app.register_blueprint(routers.ad_bp)
    app.register_blueprint(routers.profile_bp) 
    app.register_blueprint(routers.main_bp)
    with app.app_context():
        from . import routers
        return app
    
@login_manager.user_loader
def load_user(user_id):
    from .models import Profile
    profile = Profile.query.filter(Profile.id == int(user_id)).first()
    return profile