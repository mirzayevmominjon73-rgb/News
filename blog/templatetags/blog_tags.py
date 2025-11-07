# =====================================================
# 🧩 Blog ilovasi uchun maxsus Django template taglar
# =====================================================

from django import template
from django.db.models import Count
from django.utils.safestring import mark_safe
import markdown
from ..models import Post

# Django shablonlarida foydalaniladigan yangi taglar va filterlar ro‘yxatini ro‘yxatdan o‘tkazamiz
register = template.Library()


# -----------------------------------------------------
# 📊 Umumiy postlar sonini hisoblash
# -----------------------------------------------------
@register.simple_tag
def total_posts():
    """
    📈 Umumiy nashr qilingan (PUBLISHED) postlar sonini qaytaradi.

    Foydalanish:
        {% total_posts %}
    """
    return Post.objects.filter(status=Post.Status.PUBLISHED).count()


# -----------------------------------------------------
# 🕓 So‘nggi postlarni chiqarish
# -----------------------------------------------------
@register.inclusion_tag('blog/includes/latest_posts.html')
def show_latest_posts(count=5):
    """
    🆕 So‘nggi `count` ta postni chiqaradi.

    Foydalanish:
        {% show_latest_posts 5 %}

    Ushbu tag `blog/includes/latest_posts.html` shablonini yuklaydi
    va unga `latest_posts` nomli ro‘yxatni uzatadi.
    """
    latest_posts = Post.objects.filter(
        status=Post.Status.PUBLISHED
    ).order_by('-publish')[:count]
    return {'latest_posts': latest_posts}


# -----------------------------------------------------
# 💬 Eng ko‘p izoh qoldirilgan postlar
# -----------------------------------------------------
@register.simple_tag
def get_most_commented_posts(count=5):
    """
    💭 Eng ko‘p izoh (comment) qoldirilgan `count` ta postni qaytaradi.

    Foydalanish:
        {% get_most_commented_posts 3 as most_commented_posts %}
    """
    return (
        Post.objects.filter(status=Post.Status.PUBLISHED)
        .annotate(total_comments=Count('comments'))
        .order_by('-total_comments')[:count]
    )


# -----------------------------------------------------
# ✨ Markdown filter (matnni HTML ga aylantiradi)
# -----------------------------------------------------
@register.filter(name='markdown')
def markdown_format(text):
    """
    📄 Markdown formatidagi matnni HTML shaklga o‘tkazadi.

    Foydalanish:
        {{ post.body|markdown }}
    """
    return mark_safe(markdown.markdown(text))



