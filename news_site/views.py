from django.shortcuts import render
# from django.contrib.auth.decoratos import login_required
# from django.contrib.auth import logout, login as auth_login, authenticate
from .models import Article, Filter, User
import neuro


def get_filter_list(user_needed):  # Принимает имя юзера чьи фильтры надо вывести вместе с их айди
    filter_list_name = Filter.objects.filter(user=user_needed)
    filter_list_id = Filter.objects.filter(user=user_needed)
    filter_list = {}
    for i in range(len(filter_list_name)):
        filter_list[filter_list_name[i]] = filter_list_id
    return filter_list


def filtered_news(id_needed):  # Функция возвращающая отсортированный список новостей по фильтру с данным айди
    topic_user = Filter.objects.value.filter('topic', id=id_needed)
    AI_user = Filter.objects.value.filter('AI', id=id_needed)
    time_for_reading_user = Filter.objects.value.filter('time_for_reading', id=id_needed)
    filtered_news_list = Article.objects.filter(AI=AI_user, Topic=topic_user, time_for_reading=time_for_reading_user)
    return filtered_news_list


def filtered_news_request(request, id_request):
    filtered_news_list = filtered_news(id_request)
    context = {
        'filtered_news_list': filtered_news_list
    }
    return render(request, context)


def get_filter_list_request(request):
    filter_list = get_filter_list(request.user)
    context = {
        'filter_list': filter_list
    }
    return render(request, context)


def news(request):
    pass


def article_headline_list(request):  # Выводит названия всех статей
    articles_headlines = Article.objects.values('headline')
    context = {
        'articles_headlines': articles_headlines
    }
    return render(request, context)


def article(request):
    pass


def sources_list(request):  # Выводит все источники
    articles_source = Article.objects.values('source')
    context = {
        'articles_source': articles_source
    }
    return render(request, context)
    pass


def main_page(request):
    pass
