from flask import Blueprint, render_template, request

from lib.models.GreetingModel import GreetingModel


home = Blueprint("home", __name__)


@home.route("/", methods=["GET", "POST"])
def index():
    greeting = None
    if request.method == "POST":
        greeting = GreetingModel().create_greeting(request.form.get("name", ""))

    return render_template("index.html", greeting=greeting)
