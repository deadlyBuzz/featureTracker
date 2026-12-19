# TODO
A List of things to do for this project to record what's left.

## CRUD
- [X] Add and Update to Comments and Features.
  > [!Done]
  > Have the Delete and Update done for Features
  
  > [!Done]
  > All done.
- [X] Add a check that only the user that submitted can update or delete.
> [!Done]
  > All done.  
  > Would like to have prevented getting to the 'Update comment' field but its easier and quicker to do t this way

## Features
- [X] Get the Badges for Status, Type and Vote count updated.
  > [!Done]
  > Badges are done, as is the comment count (Thanks Google Gemini)
- [X] Format the 'new feature' form.
  > [!Done]
  > All done.


## Logon
- [X] Update Logon to create a User on first entry
- [X] Add validation to use entry
- [X] Update the script for [Log On] and [Log Off] button / display
    > (Javascript?)

  > [!Done]
  > Got the display working from a Python standpoint.

## Comment
- [X] Get the comment launch working
- [X] Add the comment display to the card
- [X] Pretty up the new comment card

## Votes
- [ ] :x: ~~Have to add the votes system to the page, although at this stage, it may be better to leave it out completely.~~ 
  > [!Missing]
  > Not being done.  Will take too much time.

## Overall Tasks
- [X] Add the Hover to the card.
  > [!Done]
  > All Done.
- [X] Update the 'Secret key'
  > [!Done]
  > All Done.

- [X] Address [SQLAlchemy][1] console warnings
  > [!Done]
  > The issue was with the back_populates being missing as SQLAlchemy did not know which end of the link was to be updated.

- [X] Add Validation to forms (New Feature, new Comment etc.)
- [ ] Add comments to each function and class
- [ ] Add `__repr__` function to each class.
- [X] Check why it is showing a failed GET for the font, though it's displaying ok.
  > [!Done]
  > the refrences weren't absolute.

- [X] Complete the styling for the Navbar.  Keep it simple.
  > [!Done]
  > Simple being the operative word.

- [ ] :x: ~~Add Try/Throw/Catch error checking to classes~~
> [!Missing]
> Not being done.  Will take too much time.
## Deployment
- [X] Host Database in Neon
> [!Done]
> Deployed today - a raw database.

- [X] Deploy to render
> [!Done]
> Deployed today - a raw database.

## Writeup
- [ ] Add Readme
- [ ] Include issues with the relationships and table name.
- [ ] Include DB Drop using DBBrowser for database sync.
- [ ] Include SQLAlchemy warnings


[1]: SQL Alchemy Warnings:
> 1.  C:\Users\alanp\OneDrive\Documents\UCD_FullStack\courseWork\Mod4-Databases\Assessment-Databases\Programs\FeatureTracker\.venv\Lib\site-packages\flask_sqlalchemy\extension.py:760: SAWarning: relationship 'Project.owner' will copy column users.id to column projects.projectOwner, which conflicts with relationship(s): 'User.projects' (copies users.id to projects.projectOwner). If this is not the intention, consider if these relationships should be linked with back_populates, or if viewonly=True should be applied to one or more if they are read-only. For the less common case that foreign key constraints are partially overlapping, the orm.foreign() annotation can be used to isolate the columns that should be written towards.   To silence this warning, add the parameter 'overlaps="projects"' to the 'Project.owner' relationship. (Background on this warning at: https://sqlalche.me/e/21/qzyx) (This warning originated from the `configure_mappers()` process, which was invoked automatically in response to a user-initiated operation.)
  value = self.session.get(entity, ident, **kwargs)
> 1.  C:\Users\alanp\OneDrive\Documents\UCD_FullStack\courseWork\Mod4-Databases\Assessment-Databases\Programs\FeatureTracker\.venv\Lib\site-packages\flask_sqlalchemy\extension.py:760: SAWarning: relationship 'Feature.projects' will copy column projects.id to column features.project, which conflicts with relationship(s): 'Project.features' (copies projects.id to features.project). If this is not the intention, consider if these relationships should be linked with back_populates, or if viewonly=True should be applied to one or more if they are read-only. For the less common case that foreign key constraints are partially overlapping, the orm.foreign() annotation can be used to isolate the columns that should be written towards.   To silence this warning, add the parameter 'overlaps="features"' to the 'Feature.projects' relationship. (Background on this warning at: https://sqlalche.me/e/21/qzyx) (This warning originated from the `configure_mappers()` process, which was invoked automatically in response to a user-initiated operation.)
  value = self.session.get(entity, ident, **kwargs)
> 1. C:\Users\alanp\OneDrive\Documents\UCD_FullStack\courseWork\Mod4-Databases\Assessment-Databases\Programs\FeatureTracker\.venv\Lib\site-packages\flask_sqlalchemy\extension.py:760: SAWarning: relationship 'Feature.types' will copy column types.id to column features.type, which conflicts with relationship(s): 'Type.features' (copies types.id to features.type). If this is not the intention, consider if these relationships should be linked with back_populates, or if viewonly=True should be applied to one or more if they are read-only. For the less common case that foreign key constraints are partially overlapping, the orm.foreign() annotation can be used to isolate the columns that should be written towards.   To silence this warning, add the parameter 'overlaps="features"' to the 'Feature.types' relationship. (Background on this warning at: https://sqlalche.me/e/21/qzyx) (This warning originated from the `configure_mappers()` process, which was invoked automatically in response to a user-initiated operation.)
  value = self.session.get(entity, ident, **kwargs)
> 1.  C:\Users\alanp\OneDrive\Documents\UCD_FullStack\courseWork\Mod4-Databases\Assessment-Databases\Programs\FeatureTracker\.venv\Lib\site-packages\flask_sqlalchemy\extension.py:760: SAWarning: relationship 'Feature.users' will copy column users.id to column features.submitted_by, which conflicts with relationship(s): 'User.features' (copies users.id to features.submitted_by). If this is not the intention, consider if these relationships should be linked with back_populates, or if viewonly=True should be applied to one or more if they are read-only. For the less common case that foreign key constraints are partially overlapping, the orm.foreign() annotation can be used to isolate the columns that should be written towards.   To silence this warning, add the parameter 'overlaps="features"' to the 'Feature.users' relationship. (Background on this warning at: https://sqlalche.me/e/21/qzyx) (This warning originated from the `configure_mappers()` process, which was invoked automatically in response to a user-initiated operation.)
  value = self.session.get(entity, ident, **kwargs)
> 1.  C:\Users\alanp\OneDrive\Documents\UCD_FullStack\courseWork\Mod4-Databases\Assessment-Databases\Programs\FeatureTracker\.venv\Lib\site-packages\flask_sqlalchemy\extension.py:760: SAWarning: relationship 'Comment.features' will copy column features.id to column comments.comment_assigned, which conflicts with relationship(s): 'Feature.comments' (copies features.id to comments.comment_assigned). If this is not the intention, consider if these relationships should be linked with back_populates, or if viewonly=True should be applied to one or more if they are read-only. For the less common case that foreign key constraints are partially overlapping, the orm.foreign() annotation can be used to isolate the columns that should be written towards.   To silence this warning, add the parameter 'overlaps="comments"' to the 'Comment.features' relationship. (Background on this warning at: https://sqlalche.me/e/21/qzyx) (This warning originated from the `configure_mappers()` process, which was invoked automatically in response to a user-initiated operation.)
  value = self.session.get(entity, ident, **kwargs)
> 1.  C:\Users\alanp\OneDrive\Documents\UCD_FullStack\courseWork\Mod4-Databases\Assessment-Databases\Programs\FeatureTracker\.venv\Lib\site-packages\flask_sqlalchemy\extension.py:760: SAWarning: relationship 'Comment.users' will copy column users.id to column comments.owner, which conflicts with relationship(s): 'User.comments' (copies users.id to comments.owner). If this is not the intention, consider if these relationships should be linked with back_populates, or if viewonly=True should be applied to one or more if they are read-only. For the less common case that foreign key constraints are partially overlapping, the orm.foreign() annotation can be used to isolate the columns that should be written towards.   To silence this warning, add the parameter 'overlaps="comments"' to the 'Comment.users' relationship. (Background on this warning at: https://sqlalche.me/e/21/qzyx) (This warning originated from the `configure_mappers()` process, which was invoked automatically in response to a user-initiated operation.)
  value = self.session.get(entity, ident, **kwargs)
> 1.  C:\Users\alanp\OneDrive\Documents\UCD_FullStack\courseWork\Mod4-Databases\Assessment-Databases\Programs\FeatureTracker\.venv\Lib\site-packages\flask_sqlalchemy\extension.py:760: SAWarning: relationship 'Status.features' will copy column statuses.id to column features.status, which conflicts with relationship(s): 'Feature.statuses' (copies statuses.id to features.status). If this is not the intention, consider if these relationships should be linked with back_populates, or if viewonly=True should be applied to one or more if they are read-only. For the less common case that foreign key constraints are partially overlapping, the orm.foreign() annotation can be used to isolate the columns that should be written towards.   To silence this warning, add the parameter 'overlaps="statuses"' to the 'Status.features' relationship. (Background on this warning at: https://sqlalche.me/e/21/qzyx) (This warning originated from the `configure_mappers()` process, which was invoked automatically in response to a user-initiated operation.)
  value = self.session.get(entity, ident, **kwargs)
> 1.  C:\Users\alanp\OneDrive\Documents\UCD_FullStack\courseWork\Mod4-Databases\Assessment-Databases\Programs\FeatureTracker\.venv\Lib\site-packages\flask_sqlalchemy\extension.py:760: SAWarning: relationship 'Vote.features' will copy column features.id to column votes.feature, which conflicts with relationship(s): 'Feature.votes' (copies features.id to votes.feature). If this is not the intention, consider if these relationships should be linked with back_populates, or if viewonly=True should be applied to one or more if they are read-only. For the less common case that foreign key constraints are partially overlapping, the orm.foreign() annotation can be used to isolate the columns that should be written towards.   To silence this warning, add the parameter 'overlaps="votes"' to the 'Vote.features' relationship. (Background on this warning at: https://sqlalche.me/e/21/qzyx) (This warning originated from the `configure_mappers()` process, which was invoked automatically in response to a user-initiated operation.)