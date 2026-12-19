# Readme
## introduction
At a previous company I worked with, we had a collection of tools and plug-ins that had been developed by different engineers during project delivery.
Some of these projects were designed and developed with re-usability in mind to allow future projects to be delivered faster by leveraging of existing development.
This was a very noble process however, where it fell over was in keeping track of bugs and features that would be implemented onto these tools and plug-ins for subsequent projects.
Tony would take the tracking module and implement it on his next project, find an update and implement it there and then on the new project.
When Trevor took the tracking module from the repository, it did not contain the updates made by Tony.
Or, Tony would have encountered some issues with the module during integration, and had to fix them there and now, but these fixes never made it back to the repository, so when Trevor took the module for his next project, he had to debug and fix the same issues again.


That is what this program is designed to address.
This is a Database website program that allows you to record and suggest features for projects on the database.
You can add a project if none exist, and then add features to that project, categorising them as open item (bug), improvement, etc.
Once a feature has been created, the rest of the team can log comments against that feature to define what this should look like or to ask questions of what the feature means.

## Design
I started out by designing the concept ERD as follows:
![conceptual ERD](/static/images/ERD-Conceptual_ERD.svg)
_conceptual ERD_

I then branched this out to a logical ERD:
![logical ERD](/static/images/ERD-LogicalERD.svg)

From here, I wireframed the application:
![home page](/static/images/features.svg)
_home Page / feature list_

![Feature Display](/static/images/feature.svg)
_single feature display_

![new Feature](/static/images/new-feature.svg)
_new feature form_

![new comment](/static/images/new-comment.svg)
_new comment form_

From here, i linked them all with what click brings the user to where:
![Complete Wireframe](/static/images/ERD-WireFrame.svg)
_Complete Wireframe_

and Started Developing.

## How To
Navigate to the site https://featuretracker-01ne.onrender.com/
This will start at the home page
This is the same as the feature page.
The page will show the list of features on the system.

To see the details if a feature - click on the header.
This will bring you to the page showing you more details of the feature and the comment list for that feature.

From here, you can update the feature or add a new comment.
>[!Note]
> You can only edit or delete a feature / comment if you are the owner.

Press `Comment` to add a new comment to the feature.
You can fill in your details and when ready; press `Add Comment` to add the comment.

### Logging On
Almost all of the features on the site can only be used if you log on.
To Log on, just enter your name on the logon field.
If you have not already logged on, it will be added to the user database with the email &lt;name>@example.com.


## Development
Development has been quite tricky.
Getting the details around the mapping between the classes in the models wasn't easy.
I had finally throught I had a breakthrough when I learned you could just remove the `back_populates` attribute in the relationship declaration, but this threw up a pile of errors on the log, so I had to use ==Google Gemini== to explain and help me outline the relevant 'back-populates' fields
The full development history can be seen in the Github profile https://github.com/deadlyBuzz/featureTracker/tree/main but the key summaries are as follows...

### table name:
I had a very tricky error being thrown up by SQLAlchemy.  The error wasn;t clear what the problem was 
>"sqlalchemy.exc.NoForeignKeysError: Could not determine join condition between parent/child tables on relationship Feature.statuses - there are no foreign keys linking these tables. Ensure that referencing columns are associated with a ForeignKey or ForeignKeyConstraint, or specify a 'primaryjoin' expression." 

so after tearing my bald out for a few hours,  I dumped my models.py file into ==Google Gemini== along with the error code.
I had a typo in my tablename definition 
```python
__tablename__ = 'stautses' # <- Should have read statuses
```

### Selecting the user object

I had a few issues with the line 
```python
submitted_by=User.query.first_or_404(
            db.select(User).filter_by(
                name=session['currentUser'])).id
```

not reading back the right user.  This caught me right to the last few issues, again a conversation with ==google gemini== helped me find this.

### Drop Table
During debug, I needed to drop a table after the data had not been updated.
I was missing a column in comments from the EDR.
At this point, I had a nice bit of Data here so i didn't want to delete the whole `.db` file so I downloaded DB Browser for SQL Lite https://sqlitebrowser.org/ and just dropped the talbe using using SQL from here.

### request.form.get
I had a good few issues with this, along with `return redirect()` and `return render_template()` to decide which was to be used.
During development I got a lot of errors in `request.form.get` which ate up even more time.
I ended up mapping these out from the examples:

![Default Link](/static/images/request_form_get_1.svg)
*Mapped link from my original setup that worked*

![Yonu Link](/static/images/request_form_get_2.svg)
*Mapped link from my a class example*

and even at that had to stop and step through editing, creating and viewing comments, features and projects.

### Time
>[!Quote] Time is the fire in which we burn
> *soran: Star trek ,Generations, 1994*

Though this was a smaller project and a lot of the code could have been taken from the last module, I still had lots of hiccups and delays with things being almost right or not working.
I tracked the time and work to do in the todo.md file in the repo but had to leave out some features I really wanted to achieve.
1. The Vote button.
I had really wanted to add a vote button and record votes as a tool to identify and prioritise which features to implement but Alas, it was not to be.
2. Comments
I agree, comments are really bad here.  I'm hoping that it is 'Self documenting' *(though I really hate that phrase)* and that the design docs make up for it.
3. Try/Throw/Catch
I had intended in wrapping all of these in my queries but instead I have to resort to relying on the checks and form validations I have to implement this.

I hope you enjoy using, reading and reviewing the project
Alan
