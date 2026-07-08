from django.http import HttpResponse
from django.shortcuts import render, get_object_or_404
from django.template.loader import render_to_string
from .models import Project, Testimonial
from blog.models import BlogPost


def cv(request):
    """Render the CV page."""
    return render(request, 'portfolio/cv.html')


def cv_download(request):
    """Generate and download CV as PDF."""
    html = render_to_string('portfolio/cv_pdf.html')
    try:
        from xhtml2pdf import pisa
        result = HttpResponse(content_type='application/pdf')
        result['Content-Disposition'] = 'attachment; filename="Dax_Salvator_CV.pdf"'
        pisa_status = pisa.CreatePDF(html, dest=result)
        if pisa_status.err:
            return HttpResponse(
                'Could not generate PDF. Please use your browser\'s Print → Save as PDF option instead.',
                content_type='text/plain', status=500
            )
        return result
    except ImportError:
        return HttpResponse(
            'PDF generation is not available. Please visit the <a href="/cv/">CV page</a> instead.',
            content_type='text/html', status=503
        )


def home(request):
    """Render the home page with dynamic data sections."""
    featured_projects = Project.objects.filter(featured=True)[:3]
    testimonials = Testimonial.objects.filter(featured=True)[:3]
    recent_posts = BlogPost.objects.filter(is_published=True)[:3]

    return render(request, 'portfolio/home.html', {
        'featured_projects': featured_projects,
        'testimonials': testimonials,
        'recent_posts': recent_posts,
    })


def about(request):
    """Render the about page with bio, skills, and testimonials."""
    testimonials = Testimonial.objects.filter(featured=True)[:5]
    return render(request, 'portfolio/about.html', {
        'testimonials': testimonials,
    })


def services(request):
    return render(request, 'portfolio/services.html')


def project_list(request):
    """Display all projects with optional filter."""
    filter_param = request.GET.get('filter', 'all')
    projects = Project.objects.all()

    if filter_param == 'ai':
        projects = projects.filter(ai_assisted=True)
    elif filter_param == 'web':
        projects = projects.filter(technologies__category='frontend').distinct()
    elif filter_param == 'api':
        projects = projects.filter(technologies__category='backend').distinct()

    context = {
        'projects': projects,
        'current_filter': filter_param,
    }

    # If HTMX request, return only the grid partial
    if request.headers.get('HX-Request'):
        return render(request, 'portfolio/partials/project_grid.html', context)

    return render(request, 'portfolio/project_list.html', context)


def project_detail(request, slug):
    """Display a single project case study with prev/next navigation."""
    project = get_object_or_404(Project, slug=slug)
    qs = Project.objects.all()
    prev_project = qs.filter(order__lt=project.order).last()
    next_project = qs.filter(order__gt=project.order).first()

    return render(request, 'portfolio/project_detail.html', {
        'project': project,
        'prev_project': prev_project,
        'next_project': next_project,
    })
