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


