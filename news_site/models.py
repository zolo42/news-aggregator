from django.db import models

class UnifiedEntry(models.Model):

    source_name = models.CharField(max_length=200)
    source_url = models.URLField()
    source_rss_url = models.URLField(blank=True)

    news_title = models.CharField(max_length=500, blank=True, null=True)
    news_text = models.TextField(blank=True)
    news_link = models.URLField(blank=True, null=True)
    news_date = models.DateTimeField(blank=True, null=True)
    is_ai_generated = models.BooleanField(default=False)
    fake = models.BooleanField(default=False)

    mood = models.CharField(max_length=50, blank=True, null=True)
    mood_source = models.CharField(max_length=255, blank=True, null=True)
    content_type = models.CharField(max_length=50, blank=True, null=True)
    mood_time = models.TimeField(blank=True, null=True)
    mood_date = models.DateField(blank=True, null=True)
    is_ai = models.BooleanField(default=False)
    mood_link = models.URLField(blank=True, null=True)

    def __str__(self):
        return f"{self.source_name} - {self.news_title or self.mood or 'no title'}"