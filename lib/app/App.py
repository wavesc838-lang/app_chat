from flask import Flask

from lib.controllers.HomeController import home


def create_app():
    app = Flask(__name__, template_folder="../views/templates")
    app.register_blueprint(home)
    return app
