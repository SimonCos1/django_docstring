import json
from blog.models import BlogPost
chemin = "/home/simon/PY/Udemy_Django_Docstring/src/blog_blogpost.json"

with open(chemin, "r") as f:
    data = json.load(f)
    
    for bp in data:
        BlogPost.objects.create(title=bp["title"], slug=bp["slug"], published=bp["published"], description=bp["description"], date=bp["date"])