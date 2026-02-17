# Application Blender addon for changing origin of object

# Overview

This folder contains a Blender addon - it will be written in Python and will be called "move object origin"

When it is called it will change the "origin" of the object to the chosen point (more in a second). It will then move the object so that this new origin is at the global origin 0,0,0

# User interface
when the function / addon is called it will display a small popup window with the following choices - which define where the object origin will be set

* a choice of bottom vs top (z)
* a choice of left or right  (z)
* a choice of highest or lowest y

it will also have a select box to define whether to move the object to the global origin or not

as the user changes the above user options it will call the python function and set the object origin and also move the object to 0,0,0 if the check box is chosen