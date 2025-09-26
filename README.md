# Scratch-Project-Info
1. Put the .py file in your python project's dir (This may change if I get it on PyPi)
2. Import it like this
```py
import scratchprojectinfo as spi
```
3. Define the project ID to a variable like this
```py
project = spi.setid(104)
```
4. The functions return the info, here is every function as of right now

Get the title
```py
title()
```
Get the author
```py
author()
```
Get the instructions
```py
instructions()
```
Get the notes
```py
Notes()
```
Get the date the project was intitialy created
```py
Created()
```
Get the date the project was shared
```py
daterelease()
```
Get the date the project was last modified
```py
datemodified()
```
Get the project's views
```py
views()
```
Get the project's loves
```py
loves()
```
Get the project's favorites
```py
favorites()
```
Get the project's remixes
```py
remixes()
```
5. Remember to put the project ID variable in the () like in the working example below
```py
import scratchprojectinfo as spi

project = spi.setid(104)
print("Title:", spi.title(project))
print("Author:", spi.author(project))
print("Instructions:", spi.instructions(project))
print("Notes:", spi.notes(project))
print("Created:", spi.datecreated(project))
print("Shared:", spi.daterelease(project))
print("Modified:", spi.datemodified(project))
print("Views:", spi.views(project))
print("Loves:", spi.loves(project))
print("Favorites:", spi.favorites(project))
print("Remixes:", spi.remixes(project))
```
