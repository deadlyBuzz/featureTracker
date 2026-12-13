from flask import Flask, render_template
from models import seed_data, Comment, Vote, Project, Feature, User


app = Flask(__name__)


@app.route("/")
def home():
    seed_data()
    return render_template("home.html")


if __name__ == "__main__":
    app.run(debug=True)
