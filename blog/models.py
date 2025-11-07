from django.db import models
from django.utils import timezone
from django.contrib.auth.models import User
from django.urls import reverse
from taggit.managers import TaggableManager  # 🏷️ taglarni boshqarish uchun


class Post(models.Model):
    """Blogdagi har bir post (maqola) modeli"""

    class Status(models.TextChoices):
        DRAFT = 'DF', 'Draft'          # Qoralama holat
        PUBLISHED = 'PB', 'Published'  # Nashr etilgan holat

    # Asosiy maydonlar
    title = models.CharField(max_length=250, verbose_name="Sarlavha")
    slug = models.SlugField(max_length=250, unique=True, verbose_name="Slug (URL uchun)")
    author = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='blog_posts',
        verbose_name="Muallif"
    )
    body = models.TextField(verbose_name="Post matni")
    publish = models.DateTimeField(default=timezone.now, verbose_name="E’lon qilingan vaqt")
    created = models.DateTimeField(auto_now_add=True, verbose_name="Yaratilgan vaqt")
    update = models.DateTimeField(auto_now=True, verbose_name="Yangilangan vaqt")
    status = models.CharField(
        max_length=2,
        choices=Status.choices,
        default=Status.DRAFT,
        verbose_name="Holati"
    )

    # 🏷️ Postga teglar (tags) qo‘shish
    tags = TaggableManager(verbose_name="Teglar", help_text="Postga teg(lar) qo‘shing, vergul bilan ajrating")

    class Meta:
        ordering = ['-publish']
        indexes = [
            models.Index(fields=['-publish']),
        ]
        verbose_name = "Post"
        verbose_name_plural = "Postlar"

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        """Postning to‘liq sahifasiga URL qaytaradi"""
        return reverse(
            'blog:post_detail',
            args=[self.publish.year, self.publish.month, self.publish.day, self.slug]
        )


class Comment(models.Model):
    """Postlarga qo‘yilgan izohlar modeli"""

    post = models.ForeignKey(
        Post,
        on_delete=models.CASCADE,
        related_name='comments',
        verbose_name="Post"
    )
    name = models.CharField(max_length=80, verbose_name="Ism")
    email = models.EmailField(verbose_name="Email")
    body = models.TextField(verbose_name="Izoh matni")
    created = models.DateTimeField(auto_now_add=True, verbose_name="Yaratilgan vaqt")
    updated = models.DateTimeField(auto_now=True, verbose_name="Yangilangan vaqt")
    active = models.BooleanField(default=True, verbose_name="Faol")

    class Meta:
        ordering = ['created']
        indexes = [
            models.Index(fields=['created']),
        ]
        verbose_name = "Izoh"
        verbose_name_plural = "Izohlar"

    def __str__(self):
        return f"Izoh: {self.name} → {self.post}"






    