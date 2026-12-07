from datetime import date
from sqlalchemy import Column, Integer, String, Date, ForeignKey
from sqlalchemy.orm import declarative_base, relationship

Base = declarative_base()


class User(Base):
    """ Model for the users table

    Attributes
    ----------
    id - Primary Key
    name - users name as it appears in the tale
    email - users email

    """
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    email = Coiumn(String, unique=True)

    # Relationships
    projects = relationship(
        "Project",
        back_populates="users"
    )

    features = relationship(
        "Feature",
        back_populates="users"
    )

    comments = relationship(
        "Comment",
        back_populates="users"
    )

    votes = relationship(
        "Vote",
        back_populates="users"
    )


class Status(Base):
    __tablename__ = 'stautses'
    id = Column(Integer, primary_key=True)
    title = Column(String, nullable=False, unique=True)
    description = Column(String)
    priority = Column(Integer)

    # Relationships
    features = relationship(
        "Feature",
        back_populates="statuses"
        )


class Type(Base):
    __tablename__ = 'types'
    id = Column(Integer, primary_key=True)
    title = Column(String, nullable=False, unique=True)
    description = Column(String)

    # Relationships
    features = relationship(
        "Feature",
        back_populates="types"
        )


class Project(Base):
    __tablename__ = 'projects'
    id = Column(Integer, primary_key=True)
    title = Column(String, nullable=False, unique=True)
    description = Column(String)

    # Relationships
    features = relationship(
        "Feature",
        back_populates="projects"
        )

    owner = relationship(
        "User",
        back_populates="projects"
    )


class Feature(Base):
    __tablename__ = 'features'
    id = Column(Integer, primary_key=True)
    title = Column(String, nullable=False)
    description = Column(String)
    submitted_by = Column(Integer, ForeignKey("users.id"), nullable=False)
    type = Column(Integer, ForeignKey("types.id"), nullable=False)

    # Relationships
    projects = relationship(
        "Project",
        back_populates="features"
        )

    statuses = relationship(
        "Status",
        back_populates="features"
        )

    types = relationship(
        "Type",
        back_populates="features"
        )

    comments = relationship(
        "Comment",
        back_populates="features"
        )

    votes = relationship(
        "Vote",
        back_populates="features"
        )

    users = relationship(
        "User",
        back_populates="features"
        )


class Comment(Base):
    __tablename__ = 'comments'
    id = Column(Integer, primary_key=True)
    owner = Column(Integer, ForeignKey("users.id"), nullable=False)
    comment = Column(String)
    date_submitted = Column(Date, nullable=False)
    comment_assigned = Column(Integer, ForeignKey("features.id"))

    # relationships
    features = relationship(
        "Feature",
        back_populates="comments"
        )

    users = relationship(
        "User",
        back_populates="comments"
        )


class Vote(Base):
    __tablename__ = 'votes'
    id = Column(Integer, primary_key=True)
    feature = Column(Integer, ForeignKey("features.id"))
    date_submitted = Column(Date, nullable=False)

    # relationships
    features = relationship(
        "Feature",
        back_populates="votes"
    )

    users = relationship(
        "User",
        back_populates="votes"
    )
