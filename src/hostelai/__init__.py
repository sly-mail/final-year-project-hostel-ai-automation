import os
from flask import Flask
from .config import config
from .extensions import db, login_manager
from .models import User

from .blueprints.main import main
from .blueprints.auth import auth
from .blueprints.hostels import hostels
from .blueprints.rooms import rooms
from .blueprints.allocations import allocations
from .blueprints.maintenance import maintenance
from .blueprints.feedback import feedback

def create_app(config_name='default'):
    app = Flask(__name__)
    app.config.from_object(config['default']())
    
    # Init extensions
    db.init_app(app)
    login_manager.init_app(app)
    login_manager.login_view = 'auth.login'

    # User loader
    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))

    # Register blueprints
    app.register_blueprint(main)
    app.register_blueprint(auth, url_prefix='/auth')
    app.register_blueprint(hostels)
    app.register_blueprint(rooms)
    app.register_blueprint(allocations)
    app.register_blueprint(maintenance)
    app.register_blueprint(feedback)

    return app

