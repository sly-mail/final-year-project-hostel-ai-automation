import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager

import models

from blueprints.auth import auth
from blueprints.main import main
from blueprints.hostels import hostels
from blueprints.rooms import rooms
from blueprints.allocations import allocations
from blueprints.maintenance import maintenance
from blueprints.feedback import feedback



# DATABASE

db = models.db



# APP CONFIG

app = Flask(__name__)

app.config['SECRET_KEY'] = 'tau-hostel-supersecret2024!'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///hostel.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False


# LOGIN MANAGER


from flask_login import LoginManager

login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = "auth.login"







# USER LOADER (FIXED PART)

@login_manager.user_loader
def load_user(user_id):
    return models.User.query.get(int(user_id))



# REGISTER BLUEPRINTS

app.register_blueprint(main)
app.register_blueprint(auth, url_prefix='/auth')
app.register_blueprint(hostels)
app.register_blueprint(rooms)
app.register_blueprint(allocations)
app.register_blueprint(maintenance)
app.register_blueprint(feedback)



# RUN APP

if __name__ == "__main__":
    with app.app_context():
        db.create_all()

    app.run(debug=True, host='127.0.0.1')