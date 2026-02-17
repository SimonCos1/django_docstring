from django.http import HttpResponse, JsonResponse
from django.shortcuts import render

def index(request):
    return render(request, "blog/index.html")

def article(request, numero_article):
    if numero_article in ["01", "02", "03"]:
        return render(request, f"blog/article_{numero_article}.html")
    return render(request, "blog/article_not_found.html")

def blog_posts(request):
    json_response = JsonResponse({"1": "Premier article du Blog"})
    json_response.status_code = 232
    return json_response

    # r = HttpResponse()
    # r.content = "<h1>Hello world</h1>"
    # return r