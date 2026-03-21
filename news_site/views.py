from django.shortcuts import render
from django.contrib.auth.decoratos import login_required
from django.contrib.auth import logout, login as auth_login, authenticate
from .models import Poll, PollVote, User, Complaints, Choice


def filters(request):
    pass


def news(request):
    pass


def article(request):
    pass


def sources(request):
    pass


def main_page(request):
    pass

from django.shortcuts import render
from .models import News


def news_list(request):

    news = News.objects.all().order_by("-date")

    return render(request, "news_list.html", {"news": news})
