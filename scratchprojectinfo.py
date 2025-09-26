import requests

def setid(ID):
    url = f"https://api.scratch.mit.edu/projects/{ID}"
    return requests.get(url).json()

def title(data):
    return data["title"]

def author(data):
    return data["author"]["username"]

def notes(data):
    return data["description"]

def instructions(data):
    return data["instructions"]

def datecreated(data):
    return data["history"]["created"]

def datemodified(data):
    return data["history"]["modified"]

def daterelease(data):
    return data["history"]["shared"]

def views(data):
    return data["stats"]["views"]

def loves(data):
    return data["stats"]["loves"]

def favorites(data):
    return data["stats"]["favorites"]

def remixes(data):
    return data["stats"]["remixes"]