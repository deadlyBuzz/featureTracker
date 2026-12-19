import os
from flask import Flask, render_template, request, redirect, url_for, session
from models import Project, Feature, User, db, Type, Status, Comment, seed_data
from datetime import datetime


app = Flask(__name__)
app.secret_key = os.getenv('SECRET_KEY')

if app.debug:
    # Locally, fall back to a SQLite file in the instance/ folder
    app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get(
        'DATABASE_URL',
        'sqlite:///features.db'
        )
else:
    # When deployed, the database must be set explicitly
    app.config['SQLALCHEMY_DATABASE_URI'] = os.environ['DATABASE_URL']

# Check each database connection before using it, as cloud databases
# close idle ones
app.config['SQLALCHEMY_ENGINE_OPTIONS'] = {'pool_pre_ping': True}

db.init_app(app)  # Connect the SQLAlchemy db object with the Flask app

with app.app_context():
    db.create_all()  # Create any missing tables for all the models


@app.route("/", methods=['GET'])
def home():
    features = Feature.query.all()
    return render_template('features.html', features=features)


@app.route("/", methods=['POST'])
def setUser():
    if session.get('currentUser', ''):
        print(f"Logging out user {session['currentUser']}")
        session['currentUser'] = ""
    else:
        userName = request.form['userLogon']
        session['currentUser'] = userName
        print(f"User: {session['currentUser']}")
        currentUser = db.session.query(User).filter_by(name=userName).first()
        print(f"current user: {userName} - {currentUser}")
        if currentUser is None:
            db.session.add(User(name=userName, email=f"{userName}@example.com"))
            db.session.commit()

    features = Feature.query.all()
    return render_template('features.html', features=features)


@app.route("/features")
def allFeatures():
    features = Feature.query.all()
    return render_template('features.html', features=features)


@app.route("/features/new", methods=['GET'])
def newFeature():
    projects = Project.query.all()
    statuses = Status.query.all()
    types = Type.query.all()
    return render_template(
        "new-feature.html",
        projects=projects,
        statuses=statuses,
        types=types
        )


@app.route("/features/new", methods=['POST'])
def addFeature():
    db.session.add(Feature(
        project=request.form['projectSelect'],
        title=request.form['titleInput'],
        description=request.form['descriptionInput'],
        status=request.form['statusSelect'],
        type=request.form['typeSelect'],
        submitted_by=User.query.first_or_404(
            db.select(User).filter_by(
                name=session['currentUser'])).id
    ))
    db.session.commit()
    return redirect(url_for('allFeatures'))


@app.route("/features/edit/<int:feature_id>", methods=['GET'])
def presentFeature(feature_id):
    projects = Project.query.all()
    statuses = Status.query.all()
    types = Type.query.all()
    feature = db.get_or_404(Feature, feature_id)
    return render_template(
        "edit-feature.html",
        projects=projects,
        statuses=statuses,
        types=types,
        feature=feature
        )


@app.route("/features/edit/<int:feature_id>", methods=['POST'])
def editFeature(feature_id):
    feature = db.get_or_404(Feature, feature_id)
    feature.project = request.form['projectSelect']
    feature.title = request.form['titleInput']
    feature.description = request.form['descriptionInput']
    feature.status = request.form['statusSelect']
    feature.type = request.form['typeSelect']
    db.session.commit()
    return redirect(url_for('showFeature', feature_id=feature.id))


@app.route('/features/feature/<int:feature_id>', methods=['GET'])
def showFeature(feature_id):
    feature = db.get_or_404(Feature, feature_id)
    return render_template('feature.html', feature=feature)


@app.route('/features/feature/<int:feature_id>', methods=['POST'])
def featureInteraction(feature_id):
    print(f"interacting with feature {feature_id}")
    errors = []
    currentUser = session.get('currentUser', '')

    commentButtonVal = request.form.get('commentButton')
    editButtonVal = request.form.get('editButton')
    deleteButtonVal = request.form.get('deleteButton')

    feature = db.get_or_404(Feature, feature_id)
    print(f"commentButtonVal: {commentButtonVal}")
    print(f"editButtonVal: {editButtonVal}")
    print(f"deleteButtonVal: {deleteButtonVal}")

    if (commentButtonVal is not None):
        print("Commenting loading")
        return redirect(url_for('addComment', feature_id=feature.id))
    if (editButtonVal is not None):
        print("Editing loading")
        if currentUser == feature.users.name:
            return redirect(url_for('presentFeature', feature_id=feature.id))
        else:
            errors.append(f"only user {feature.users.name} can edit this feature")
            return render_template('feature.html', feature=feature, errors=errors)

    if (deleteButtonVal is not None):
        print("Deleting feature")
        if currentUser == feature.users.name:
            db.session.delete(feature)
            db.session.commit()
            return redirect(url_for('allFeatures'))
        else:
            errors.append(f"only user {feature.users.name} can delete this feature")
            return render_template('feature.html', feature=feature, errors=errors)

    return render_template('feature.html', feature=feature)


@app.route('/features/feature/<int:feature_id>/newcomment', methods=['POST', 'GET'])
def addComment(feature_id):
    feature = db.get_or_404(Feature, feature_id)

    if request.method == 'GET':
        return render_template('newcomment.html', feature=feature)

    db.session.add(Comment(
        title=request.form.get('commentTitle'),
        comment=request.form.get('commentText'),
        date_submitted=datetime.today(),
        owner=User.query.first_or_404(
            db.select(User).filter_by(
                name=session['currentUser'])).id,
        features=feature
    ))
    db.session.commit()
    return redirect(url_for('showFeature', feature_id=feature_id))


@app.route('/comments/<int:comment_id>', methods=['GET'])
def interactComment(comment_id):
    errors = []
    comment = db.get_or_404(Comment, comment_id)
    return render_template('editcomment.html', comment=comment, errors=errors)


@app.route('/comments/<int:comment_id>', methods=['POST'])
def updateComment(comment_id):
    errors = []
    currentUser = session.get('currentUser', '')
    comment = db.get_or_404(Comment, comment_id)
    feature = comment.features
    delButtonVal = request.form.get('deleteButton')
    updateButtonVal = request.form.get('updateButton')
    cancelButtonVal = request.form.get('cancelButton')
    print(f"delButton: {delButtonVal}")
    print(f"updButton: {updateButtonVal}")
    print(f"cancelButton: {cancelButtonVal}")

    if (delButtonVal is not None):
        if currentUser == comment.users.name:
            print(f"Deleting Comment titled {comment.title}")
            db.session.delete(comment)
            db.session.commit()
            return redirect(url_for('showFeature', feature_id=feature.id))
        else:
            errors.append(f'only user {comment.users.name} can Delete this comment')
            return render_template('editcomment.html', comment=comment, errors=errors)

    if (updateButtonVal is not None):
        if currentUser == comment.users.name:
            print(f"Updating Comment titled {comment.title}")
            comment.title = request.form.get('commentTitle')
            comment.comment = request.form.get('commentText')
            db.session.commit()
            return redirect(url_for('showFeature', feature_id=feature.id))
        else:
            errors.append(f'only user {comment.users.name} can Update this comment')
            return render_template('editcomment.html', comment=comment, errors=errors)

    if (cancelButtonVal is not None):
        return redirect(url_for('showFeature', feature_id=feature.id))

    return render_template('editcomment.html', comment=comment, errors=errors)


@app.route('/projects/newProject', methods=['GET'])
def newProject():
    return render_template('new-project.html')


@app.route('/projects/newProject', methods=['POST'])
def createProject():
    currentUser = session.get('currentUser', '')
    projectTitle = request.form.get('titleInput')
    projectDescription = request.form.get('descriptionInput')
    user = db.session.scalar(
        db.select(User).where(User.name == currentUser))
    db.session.add(Project(
        title=projectTitle,
        description=projectDescription,
        owner=user
    ))
    db.session.commit()
    projects = Project.query.all()
    errors = []
    return render_template('projects.html', errors=errors, projects=projects)


@app.route('/projects/delete/<int:project_id>', methods=['POST'])
def deleteProject(project_id):
    project = db.get_or_404(Project, project_id)
    errors = []
    currentUser = session.get('currentUser', '')
    if currentUser == project.owner.name:
        db.session.delete(project)
        db.session.commit()
    else:
        errors.append(f"Only user {project.owner.name} can Delete project {project.title}")

    projects = Project.query.all()
    return render_template('projects.html', errors=errors, projects=projects)


@app.route('/projects/')
def showProjects():
    errors = []
    projects = Project.query.all()
    return render_template('projects.html', errors=errors, projects=projects)

@app.route('/seed')
def seedTables():
    seed_data()
    features = Feature.query.all()
    return render_template('features.html', features=features)

if __name__ == "__main__":
    app.run(debug=True)
