# blog/sitemaps.py
# ============================================
# 🌐 Blog uchun XML Sitemap konfiguratsiyasi
# ============================================

from django.contrib.sitemaps import Sitemap
from .models import Post


class PostSitemap(Sitemap):
    """
    🗺️ Har bir nashr qilingan post uchun XML sitemap elementi hosil qiladi.
    Bu fayl Google, Yandex kabi qidiruv tizimlari uchun kerak bo‘ladi.
    """

    changefreq = 'weekly'  # Har hafta yangilanishi mumkin
    priority = 0.9         # Muhimlik darajasi (0 dan 1 gacha)

    def items(self):
        """📦 Sitemapda chiqadigan obyektlar ro‘yxati"""
        return Post.published.all()

    def lastmod(self, obj):
        """🕒 Har bir post oxirgi yangilangan vaqtini qaytaradi"""
        return obj.updated
