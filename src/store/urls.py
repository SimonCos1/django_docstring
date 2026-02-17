from django.urls import path
from .views import books


urlpatterns = [
    path("", books, name="store-index"),

]

# path("article-<str:numero_article>", article, name="article"),
# path("blog-posts/", blog_posts),