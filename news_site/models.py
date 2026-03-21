from django.db import models


class Source(models.Model):
    name = models.CharField(max_length=200)
    url = models.URLField()
    rss_url = models.URLField(blank=True)

    def __str__(self):
        return self.name


class News(models.Model):
    title = models.CharField(max_length=500)
    text = models.TextField(blank=True)
    link = models.URLField()
    date = models.DateTimeField()

    source = models.ForeignKey(Source, on_delete=models.CASCADE)

    is_ai_generated = models.BooleanField(default=False)

    def __str__(self):
        return self.title




from django.db import models

class MoodEntry(models.Model):
    mood = models.CharField(max_length=50)
    source = models.CharField(max_length=255)
    content_type = models.CharField(max_length=50)
    time = models.TimeField()
    date = models.DateField()
    is_ai = models.BooleanField(default=False)
    link = models.URLField(blank=True, null=True)

    def str(self):
        return f"{self.mood} - {self.date}"