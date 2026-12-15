import os
from flask import Flask, render_template
from models import seed_data, Comment, Project, Feature, User, db, Type, Status


app = Flask(__name__)


if app.debug:
    # Locally, fall back to a SQLite file in the instance/ folder
    app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get('DATABASE_URL', 'sqlite:///features.db')
else:
    # When deployed, the database must be set explicitly
    app.config['SQLALCHEMY_DATABASE_URI'] = os.environ['DATABASE_URL']

# Check each database connection before using it, as cloud databases close idle ones
app.config['SQLALCHEMY_ENGINE_OPTIONS'] = {'pool_pre_ping': True}

db.init_app(app)  # Connect the SQLAlchemy db object with the Flask app

with app.app_context():
    db.create_all()  # Create any missing tables for all the models


@app.route("/")
def home():
    seed_data()
    return render_template("home.html")


@app.route("/features")
def allFeatures():
    features = Feature.query.all()
    return render_template('features.html', features=features)


@app.route("/features/new")
def newFeature():
    projects = Project.query.all()
    statuses = Status.query.all()
    types = Type.query.all()
    return render_template("new-feature.html", projects=projects, statuses=statuses, types=types)


if __name__ == "__main__":
    app.run(debug=True)
