from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


class User(db.Model):
    """ Model for the users table

    Attributes
    ----------
    id - Primary Key
    name - users name as it appears in the tale
    email - users email

    """
    __tablename__ = 'users'
    id = db.mapped_column(db.Integer, primary_key=True)
    name = db.mapped_column(db.String, nullable=False)
    email = db.mapped_column(db.String, unique=True)

    # Relationships
    projects = db.relationship(
        "Project",
        back_populates="owner"
    )

    features = db.relationship(
        "Feature",
        back_populates="users"
    )

    comments = db.relationship(
        "Comment",
        back_populates="users"
    )

    votes = db.relationship(
        "Vote",
        back_populates="users"
    )


class Status(db.Model):
    __tablename__ = 'stautses'
    id = db.mapped_column(db.Integer, primary_key=True)
    title = db.mapped_column(db.String, nullable=False, unique=True)
    description = db.mapped_column(db.String)

    # Relationships
    features = db.relationship(
        "Feature",
        back_populates="statuses"
        )


class Type(db.Model):
    __tablename__ = 'types'
    id = db.mapped_column(db.Integer, primary_key=True)
    title = db.mapped_column(db.String, nullable=False, unique=True)
    description = db.mapped_column(db.String)
    priority = db.mapped_column(db.Integer)

    # Relationships
    features = db.relationship(
        "Feature",
        back_populates="types"
        )


class Project(db.Model):
    __tablename__ = 'projects'
    id = db.mapped_column(db.Integer, primary_key=True)
    title = db.mapped_column(db.String, nullable=False, unique=True)
    description = db.mapped_column(db.String)
    projectOwner = db.mapped_column(db.Integer, db.ForeignKey("users.id"))

    # Relationships
    features = db.relationship(
        "Feature",
        back_populates="projects",
        cascade='all, delete-orphan'
        )

    owner = db.relationship(
        "User",
        back_populates="owner"
    )


class Feature(db.Model):
    __tablename__ = 'features'
    id = db.mapped_column(db.Integer, primary_key=True)
    title = db.mapped_column(db.String, nullable=False)
    description = db.mapped_column(db.String)
    submitted_by = db.mapped_column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    type = db.mapped_column(db.Integer, db.ForeignKey("types.id"), nullable=False)
    status = db.mapped_column(db.Integer, db.ForeignKey("statuses.id"), nullable=False)

    # Relationships
    projects = db.relationship(
        "Project",
        back_populates="features"
        )

    statuses = db.relationship(
        "Status",
        back_populates="features"
        )

    types = db.relationship(
        "Type",
        back_populates="features"
        )

    comments = db.relationship(
        "Comment",
        back_populates="features",
        cascade='all, delete-orphan'
        )

    votes = db.relationship(
        "Vote",
        back_populates="features",
        cascade='all, delete-orphan'
        )

    users = db.relationship(
        "User",
        back_populates="features"
        )


class Comment(db.Model):
    __tablename__ = 'comments'
    id = db.mapped_column(db.Integer, primary_key=True)
    owner = db.mapped_column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    comment = db.mapped_column(db.String)
    date_submitted = db.mapped_column(db.Date, nullable=False)
    comment_assigned = db.mapped_column(db.Integer, db.ForeignKey("features.id"))

    # relationships
    features = db.relationship(
        "Feature",
        back_populates="comments"
        )

    users = db.relationship(
        "User",
        back_populates="comments"
        )


class Vote(db.Model):
    __tablename__ = 'votes'
    id = db.mapped_column(db.Integer, primary_key=True)
    feature = db.mapped_column(db.Integer, db.ForeignKey("features.id"))
    date_submitted = db.mapped_column(db.Date, nullable=False)
    owner = db.mapped_column(db.Integer, db.ForeignKey("users.id"))
    feature = db.mapped_column(db.Integer, db.ForeignKey("feature.id"))
        

    # relationships
    features = db.relationship(
        "Feature",
        back_populates="votes"
    )

    users = db.relationship(
        "User",
        back_populates="votes"
    )


def seed_data():

    users = [] 
    users.append(User(name="Alan", email="alan.curley@example.com"))

    projects = []
    projects.append(Project(title="Step Sequencer", description="Object to look after Step sequences for manufacturing processes", projectOwner=users[0]))
    projects.append(Project(title="Electric Gripper", description="Object to abstract electric gripper functions", projectOwner=users[0]))
    projects.append(Project(title="datalogger", description="object and convenience functions to record process data for debug.", projectOwner=users[0]))
    projects.append(Project(title="tracking", description="library of functions to manage product tracking in the machine", projectOwner=users[0]))

    statuses = []
    statuses.append(Status(title="Proposed", description="Suggested Feature, not accepted or guaranteed to be implemented or confirmed"))
    statuses.append(Status(title="Accepted", description="Either confirmed for an open item or but, or verified as a feature to be implemented"))
    statuses.append(Status(title="Rejected", description="No going to be implemented"))
    statuses.append(Status(title="In Progress", description="Currently in development or being implemented into a future release"))
    statuses.append(Status(title="Maturing", description="has been implemented but is either in testing or monitoring to verify success"))
    statuses.append(Status(title="Complete", description="Complete"))
    statuses.append(Status(title="Abandoned", description="Was in progress but decisions have been made that this is no longer going forward."))
    statuses.append(Status(title="Removed", description="Was implemented but failed testing or issues hightligted during maturing"))

    types = []
    types.append(Type(title="New Feature", description="something completely new to be added to the project", priority="3"))
    types.append(Type(title="improvement", description="an update to a project that makes it work better within the exiting functionality", priority="3"))
    types.append(Type(title="Open Item", description="Something that has been identified as a possible issue that may need to be closed", priority="2"))
    types.append(Type(title="Critical", description="Needs to be updated now", priority="1"))
    types.append(Type(title="aesthetic", description="No functionality updtates but making the system prettier and more visually appealing", priority="5"))

    print("Seed Data complete")
