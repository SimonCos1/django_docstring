from datetime import datetime
from django.shortcuts import render


def index(request):
    prenom = "Simon"
    date = datetime.now()
    return render(request, "DocBlog/index.html", context={"prenom": prenom, "date": date})