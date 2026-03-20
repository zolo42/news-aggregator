import requests
import json


def get_slug(data):
    slugs = []
    for article in data:
        if 'slug' in article and article['slug']:
            slugs.append(article['slug'])
    return slugs


def get_id(data):
    ids = []
    for article in data:
        if 'id' in article and article['id']:
            ids.append(article['id'])
    return ids


def get_title(data):
    titles = []
    for article in data:
        if 'title' in article and article['title']:
            titles.append(article['title'])
    return titles


def igromania():
    url = "https://www.igromania.ru/api/v3/materials/?offset=0&limit=5&verticals=igrovyie-novosti&tags=&author=&order="
    url_igromania = "https://www.igromania.ru/news/"
    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
        titles = get_title(data)
        ids = get_id(data)
        slugs = get_slug(data)
        if titles and slugs and ids:
            print("Найденные заголовки статей и их ссылки:")
            for i in range(len(titles)):
                print(f"{titles[i]}: {url_igromania}{ids[i]}/{slugs[i]}")
        else:
            print("Заголовки статей не найдены в полученных данных.")

    except requests.exceptions.RequestException as e:
        print(f"Ошибка при выполнении HTTP-запроса: {e}")
    except json.JSONDecodeError:
        print("Ошибка при декодировании JSON-ответа. Ответ сервера не является валидным JSON.")
    except Exception as e:
        print(f" Произошла непредвиденная ошибка: {e}")
