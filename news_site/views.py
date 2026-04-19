from django.shortcuts import render
# from django.contrib.auth.decoratos import login_required
# from django.contrib.auth import logout, login as auth_login, authenticate
from .models import Article, Filter, User
import neuro


def get_filter_list(user_needed):
    filter_list = Filter.objects.filter(user=user_needed)
    return filter_list


def filtered_news(request):
    topic_user = Filter.objects.value.filter('topic', user=request.user)
    AI_user = Filter.objects.value.filter('AI', user=request.user)
    time_for_reading_user = Filter.objects.value.filter('time_for_reading', user=request.user)
    filtered_news_list = Article.objects.filter(AI=AI_user, Topic=topic_user, time_for_reading=time_for_reading_user)
    context = {
        'filtered_news_list': filtered_news_list
    }
    return render(request, context)


def news(request):
    pass


def article_headline_list(request):
    articles_headlines = Article.objects.values('headline')
    context = {
        'articles_headlines': articles_headlines
    }
    return render(request, context)


def article(request):
    pass


def sources_list(request):
    articles_source = Article.objects.values('source')
    context = {
        'articles_source': articles_source
    }
    return render(request, context)
    pass


def main_page(request):
    pass
