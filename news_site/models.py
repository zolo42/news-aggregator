from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator

class Topic(models.Model):
    name = models.CharField(max_length=100, unique=True, verbose_name="Название тематики")
    slug = models.SlugField(unique=True)

    def __str__(self):
        return self.name

class UnifiedEntry(models.Model):
    SOURCE_TYPE_CHOICES = [
        ('official', 'Официальное СМИ'),
        ('unofficial', 'Неофициальное СМИ'),
        ('rumor', 'Слухи'),
    ]
    source_name = models.CharField(max_length=200, verbose_name="Название источника")
    source_url = models.URLField(verbose_name="URL источника")
    source_rss_url = models.URLField(blank=True, verbose_name="RSS источника")
    source_type = models.CharField(
        max_length=20, choices=SOURCE_TYPE_CHOICES, default='unofficial',
        verbose_name="Тип источника"
    )

    news_title = models.CharField(max_length=500, blank=True, null=True, verbose_name="Заголовок")
    news_text = models.TextField(blank=True, verbose_name="Текст")
    news_link = models.URLField(blank=True, null=True, verbose_name="Ссылка на новость")
    news_date = models.DateTimeField(blank=True, null=True, verbose_name="Дата публикации")

    MEDIA_TYPE_CHOICES = [
        ('video', 'Видео'),
        ('audio', 'Аудио'),
        ('text', 'Текст'),
    ]
    media_type = models.CharField(
        max_length=10, choices=MEDIA_TYPE_CHOICES, default='text',
        verbose_name="Тип медиа"
    )

    SENTIMENT_CHOICES = [
        ('positive', 'Положительная'),
        ('negative', 'Отрицательная'),
        ('neutral', 'Нейтральная'),
    ]
    sentiment = models.CharField(
        max_length=10, choices=SENTIMENT_CHOICES, default='neutral',
        verbose_name="Тональность"
    )

    is_ai_generated = models.BooleanField(default=False, verbose_name="Создано нейросетью")

    mood = models.CharField(max_length=50, blank=True, null=True, verbose_name="Настроение")
    mood_source = models.CharField(max_length=255, blank=True, null=True, verbose_name="Внешний источник настроения")
    mood_link = models.URLField(blank=True, null=True, verbose_name="Ссылка на настроение")
    mood_date = models.DateField(blank=True, null=True, verbose_name="Дата настроения")
    mood_time = models.TimeField(blank=True, null=True, verbose_name="Время настроения")

    views_count = models.PositiveIntegerField(default=0, verbose_name="Количество просмотров")
    likes_count = models.PositiveIntegerField(default=0, verbose_name="Лайки")

    reading_time_seconds = models.PositiveIntegerField(
        default=60, validators=[MinValueValidator(1)],
        verbose_name="Время прочитывания (сек)"
    )

    topics = models.ManyToManyField(Topic, related_name='entries', blank=True, verbose_name="Тематики")

    def __str__(self):
        return f"{self.source_name} - {self.news_title or self.mood or 'без заголовка'}"

    class Meta:
        indexes = [
            models.Index(fields=['news_date']),
            models.Index(fields=['-views_count']),
            models.Index(fields=['source_type']),
            models.Index(fields=['sentiment']),
            models.Index(fields=['is_ai_generated']),
            models.Index(fields=['media_type']),
        ]
        ordering = ['-news_date']

class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    saved_filters = models.JSONField(default=dict, blank=True, verbose_name="Сохранённые фильтры")
    favorite_topics = models.ManyToManyField(Topic, blank=True, verbose_name="Любимые тематики")

    def __str__(self):
        return f"Профиль {self.user.username}"