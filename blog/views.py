# blog/views.py
from django.shortcuts import render, get_object_or_404
from django.core.mail import send_mail
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from django.db.models import Count, Q
from taggit.models import Tag

from .models import Post
from .forms import CommentForm, EmailPostForm, SearchForm


# ============================
# 📜 Barcha postlar yoki teg bo‘yicha ro‘yxat
# ============================
def post_list(request, tag_slug=None):
    posts_list = Post.objects.filter(status=Post.Status.PUBLISHED).order_by('-publish')
    tag = None

    if tag_slug:
        tag = get_object_or_404(Tag, slug=tag_slug)
        posts_list = posts_list.filter(tags__in=[tag])

    # Sahifalash (pagination)
    paginator = Paginator(posts_list, 3)
    page_number = request.GET.get('page', 1)

    try:
        posts = paginator.page(page_number)
    except PageNotAnInteger:
        posts = paginator.page(1)
    except EmptyPage:
        posts = paginator.page(paginator.num_pages)

    return render(request, 'blog/post_list.html', {'posts': posts, 'tag': tag})


# ============================
# 📰 Bitta postning batafsil sahifasi
# ============================
def post_detail(request, year, month, day, post):
    post = get_object_or_404(
        Post,
        status=Post.Status.PUBLISHED,
        slug=post,
        publish__year=year,
        publish__month=month,
        publish__day=day,
    )

    comments = post.comments.filter(active=True)
    new_comment = None

    if request.method == 'POST':
        comment_form = CommentForm(data=request.POST)
        if comment_form.is_valid():
            new_comment = comment_form.save(commit=False)
            new_comment.post = post
            new_comment.save()
    else:
        comment_form = CommentForm()

    # O‘xshash postlar (teglar bo‘yicha)
    post_tags_ids = post.tags.values_list('id', flat=True)
    similar_posts = Post.objects.filter(
        status=Post.Status.PUBLISHED,
        tags__in=post_tags_ids
    ).exclude(id=post.id)
    similar_posts = similar_posts.annotate(
        same_tags=Count('tags')
    ).order_by('-same_tags', '-publish')[:4]

    return render(
        request,
        'blog/post_detail.html',
        {
            'post': post,
            'comments': comments,
            'new_comment': new_comment,
            'comment_form': comment_form,
            'similar_posts': similar_posts,
        }
    )


# ============================
# 📧 Postni email orqali ulashish
# ============================
def post_share(request, post_id):
    post = get_object_or_404(Post, id=post_id, status=Post.Status.PUBLISHED)
    sent = False

    if request.method == 'POST':
        form = EmailPostForm(request.POST)
        if form.is_valid():
            cd = form.cleaned_data
            post_url = request.build_absolute_uri(post.get_absolute_url())
            subject = f"{cd['name']} sizga '{post.title}' maqolasini tavsiya qiladi"
            message = (
                f"'{post.title}' maqolasini bu manzilda o‘qing: {post_url}\n\n"
                f"{cd['name']}ning izohi: {cd['comments']}"
            )
            send_mail(
                subject,
                message,
                'mirzayevmominjon73@gmail.com',
                [cd['to']],
                fail_silently=False,
            )
            sent = True
    else:
        form = EmailPostForm()

    return render(request, 'blog/share.html', {'post': post, 'form': form, 'sent': sent})


# ============================
# 💬 Izoh yuborish
# ============================
def post_comment(request, post_id):
    post = get_object_or_404(Post, id=post_id, status=Post.Status.PUBLISHED)
    comment = None

    if request.method == 'POST':
        form = CommentForm(data=request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.post = post
            comment.save()
    else:
        form = CommentForm()

    return render(request, 'blog/includes/comment_from.html', {'form': form, 'comment': comment})


# ============================
# 🔍 Postlarni qidirish
# ============================
def post_search(request):
    form = SearchForm()
    query = None
    results = []

    if 'query' in request.GET:
        form = SearchForm(request.GET)
        if form.is_valid():
            query = form.cleaned_data['query']
            results = Post.objects.filter(
                Q(title__icontains=query) | Q(body__icontains=query),
                status=Post.Status.PUBLISHED
            )

    return render(request, 'blog/post_search.html', {'form': form, 'query': query, 'results': results})








