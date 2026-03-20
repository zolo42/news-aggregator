import requests
from typing import Optional
from datetime import datetime
from bs4 import BeautifulSoup


class MeduzaParser:
    def __init__(self, phrase_search: str):
        self.phrase_search = phrase_search
        self.api = 'https://meduza.io/api/w5/new_search'
        self.request_body = {'term': self.phrase_search,
                             'per_page': 15,
                             'locale': 'ru'}

    def send_request(self, page: int) -> Optional[tuple]:
        '''Get the json response from the Meduza
        hidden API.
        '''
        params = {
            **self.request_body,
            'page': page
        }
        for attempt in range(5):
            try:
                response = requests.get(self.api, params=params,
                                        verify=False).json()
                print('Got a response')
                return response['documents'], response['_count']

            except Exception as e:
                print(f"Can't get a response for api request - {e}")
                continue

        return None

    def get_page(self, link: str) -> Optional[str]:
        '''Get the html page of article
        from url request.
        '''
        try:
            html = requests.get(link).text
            return html

        except Exception as e:
            print(f"Can't get a response from page")
            return None

    def parse_article(self, link: str, data: dict) -> Optional[dict]:
        '''Get article metadata and main text.
        Using BeautifulSoup to parse html page.
        '''
        try:
            tag = data['tag']
        except KeyError:
            tag = 'новости'

        title = data['title'].replace('\xa0', ' ')

        url = 'https://meduza.io/' + link
        html = self.get_page(url)
        if not html:
            return None

        soup = BeautifulSoup(html, 'html.parser')

        date = None
        date_tag = soup.find('time',
                             attrs={'data-testid': 'timestamp'})
        if date_tag:
            date_str = date_tag.text
            if 'назад' not in date_str:
                date = str(datetime.strptime(date_str.split(', ')[1],
                                             '%d %B %Y').date())
        text = None
        text_tag = soup.find('div', class_=[
            'GeneralMaterial-module-article',
            'SlidesMaterial-module-slides'
        ])
        if text_tag:
            text = text_tag.text.replace('\xa0', ' ')

        article_data = {
            'title': title,
            'tag': tag,
            'date': date,
            'link': url,
            'text': text
        }

        return article_data


page = int(input('Enter the page number: '))
parser = MeduzaParser('путин')
answer_from_site = parser.send_request(page)
parse_title = parser.parse_article(answer_from_site)
print(answer_from_site)
print(parse_title)