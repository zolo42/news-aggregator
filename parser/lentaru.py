import requests
import json


def lenta():
    url = "https://api.lenta.ru/v4-alfa/topics/all?limit=10&filter[type]=Topic::News"
    url_lenta = "https://lenta.ru/"
    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
        article = {}
        if 'topics' in data and isinstance(data['topics'], list):
            for topic in data['topics']:
                if (('headline' in topic and topic['headline'] and 'info' in topic['headline'] and topic['headline']['info'] and 'title' in topic['headline']['info']) and
                        ('headline' in topic and topic['headline'] and 'info' in topic['headline'] and topic['headline']['info'] and'id' in topic['headline']['info'])):
                    article[(topic['headline']['info']['title'])] = url_lenta + topic['headline']['info']['id']
        if article:
            print("Найденные заголовки статей и их ссылки:")
            for title, urls in article.items():
                print(f"{title}: {urls}")
        else:
            print("Заголовки статей не найдены в полученных данных.")

    except requests.exceptions.RequestException as e:
        print(f"Ошибка при выполнении HTTP-запроса: {e}")
    except json.JSONDecodeError:
        print("Ошибка при декодировании JSON-ответа. Ответ сервера не является валидным JSON.")
    except Exception as e:
        print(f" Произошла непредвиденная ошибка: {e}")