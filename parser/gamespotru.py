import requests
import json


def get_internal(data):
    internals = []
    if 'news' in data and isinstance(data['news'], list):
        for news in data['news']:
            if 'internal_link' in news and news['internal_link']:
                internals.append(news['title'])
    return internals


def get_titles(data):
    titles = []
    if 'title' in data and isinstance(data['title'], list):
        for news in data['title']:
            if 'title' in news and news['title']:
                titles.append(news['title'])
    return titles


def gamesport():
    global article
    url = "https://gamespot.by/news/index.php?load_more=1&offset=0"
    url_gamesport = "https://gamespot.by/"
    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
        titles = get_titles(data)
        internals = get_internal(data)
        article = {}
        if titles and internals:
            for i in range(len(titles)):
                url = url_gamesport + internals[i]
                article[titles[i]] = url
        else:
            print("Заголовки статей не найдены в полученных данных.")
    except requests.exceptions.RequestException as e:
        print(f"Ошибка при выполнении HTTP-запроса: {e}")
    except json.JSONDecodeError:
        print("Ошибка при декодировании JSON-ответа. Ответ сервера не является валидным JSON.")
    except Exception as e:
        print(f" Произошла непредвиденная ошибка: {e}")
    return article