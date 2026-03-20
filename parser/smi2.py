import requests
import json


def smi2ru():
    url = "https://smi2.ru/data/js/93295.js"
    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
        article = {}
        if data['news']:
            for news in data['news']:
                if (('title' in news and news['title']) and
                        ('url' in news and news['url'])):
                    article[(news['title'])] = news['url']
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