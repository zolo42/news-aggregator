from django.urls import path
from . import views

urlpatterns = [
    path("", views.news_list, name="news_list"),
]

from django.contrib import admin
from django.urls import path, include


urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('news_site.urls')),
]

