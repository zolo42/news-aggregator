import requests
import json


def gazetaru():
    url = ("https://rcm.rambler.ru/api/v2/blocks/5f7a994c4d464648b8570353f26d3003/recommendations?limit=20&adtech_uid"
           "=740d647d-4b6e-4764-a02f-c6a956e654cc&adtech_uid_scope=gazeta.ru&item_id=1731&item_url=/")
    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
        article = {}
        if 'recommendations' in data and isinstance(data['recommendations'], list):
            for recommendations in data['recommendations']:
                if (('item_title' in recommendations and recommendations['item_title']) and
                        ('item_url' in recommendations and recommendations['item_url'])):
                    article[(recommendations['item_title'])] = recommendations['item_url']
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

