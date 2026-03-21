import feedparser
from .models import Source, News


def parse_rss():

    sources = Source.objects.all()

    for source in sources:

        feed = feedparser.parse(source.rss_url)

        for entry in feed.entries:

            News.objects.get_or_create(
                link=entry.link,
                defaults={
                    "title": entry.title,
                    "text": entry.summary,
                    "date": entry.published,
                    "source": source,
                }
            )
