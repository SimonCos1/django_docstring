from django.urls import path
from .views import index, article, blog_posts

urlpatterns = [
    path("", index, name="blog-index"),
    path("article-<str:numero_article>", article, name="article"),
    path("blog-posts/", blog_posts),
]