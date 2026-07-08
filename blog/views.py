from django.shortcuts import render, get_object_or_404
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger

from .models import BlogPost


def blog_list(request):
    """Display paginated list of published blog posts."""
    posts = BlogPost.objects.filter(is_published=True)
    paginator = Paginator(posts, 6)  # 6 posts per page
    page = request.GET.get('page', 1)

    try:
        page_obj = paginator.page(page)
    except PageNotAnInteger:
        page_obj = paginator.page(1)
    except EmptyPage:
        page_obj = paginator.page(paginator.num_pages)

    # Only show a subset of pages for the paginator display
    paginator_range = _get_page_range(paginator, page_obj.number)

    context = {
        'page_obj': page_obj,
        'paginator_range': paginator_range,
        'meta_description': 'Read articles about web development, Django, AI-assisted development, and modern full-stack practices.',
        'og_title': 'Blog — Dax Salvator',
        'og_description': 'Articles about web development, Django, HTMX, AI-assisted coding, and more.',
    }
    return render(request, 'portfolio/blog_list.html', context)


def blog_detail(request, slug):
    """Display a single blog post with prev/next navigation."""
    post = get_object_or_404(BlogPost, slug=slug, is_published=True)

    # Get published posts ordered by published_at (ascending) for prev/next
    published = list(BlogPost.objects.filter(is_published=True).order_by('published_at'))
    try:
        current_index = published.index(post)
    except ValueError:
        current_index = -1

    prev_post = published[current_index - 1] if current_index > 0 else None
    next_post = published[current_index + 1] if current_index < len(published) - 1 else None

    context = {
        'post': post,
        'prev_post': prev_post,
        'next_post': next_post,
        'meta_description': post.excerpt[:160] if post.excerpt else f'Read {post.title}',
        'og_title': f'{post.title} — Dax Salvator',
        'og_description': post.excerpt[:160] if post.excerpt else f'Read {post.title}',
    }
    return render(request, 'portfolio/blog_detail.html', context)


def _get_page_range(paginator, current_page, window=2):
    """Generate a compact page range for pagination display."""
    start = max(1, current_page - window)
    end = min(paginator.num_pages, current_page + window) + 1
    return range(start, end)
