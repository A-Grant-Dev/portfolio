def nav_context(request):
    """Provide navigation context to all templates."""
    return {
        'nav_links': [
            {'name': 'Home', 'url': '/', 'is_active': request.path == '/'},
            {'name': 'Services', 'url': '/services/', 'is_active': request.path == '/services/'},
            {'name': 'Projects', 'url': '/projects/', 'is_active': request.path.startswith('/projects')},
            {'name': 'About', 'url': '/about/', 'is_active': request.path == '/about/'},
            {'name': 'CV', 'url': '/cv/', 'is_active': request.path.startswith('/cv')},
            {'name': 'Blog', 'url': '/blog/', 'is_active': request.path.startswith('/blog')},
            {'name': 'Contact', 'url': '/contact/', 'is_active': request.path == '/contact/'},
        ],
        'current_path': request.path,
    }
