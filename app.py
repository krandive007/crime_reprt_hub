from flask import Flask, render_template
from models import db

app = Flask(__name__)

app.config["SECRET_KEY"] = "crimehub"

import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))
app.config["SQLALCHEMY_DATABASE_URI"] = f"sqlite:///{os.path.join(BASE_DIR, 'database', 'crime.db')}"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

print("BASE_DIR:", BASE_DIR)
print("DATABASE URI:", app.config["SQLALCHEMY_DATABASE_URI"])
db.init_app(app)


@app.route("/")
def home():
    return render_template("home.html")


with app.app_context():
    db.create_all()


if __name__ == "__main__":
    app.run(debug=True)