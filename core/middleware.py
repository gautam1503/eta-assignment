from django.utils.deprecation import MiddlewareMixin
from django.middleware.csrf import CsrfViewMiddleware
from django.http import HttpResponseForbidden


class CustomCsrfMiddleware(MiddlewareMixin):
    def process_request(self, request):
        # Skip CSRF for API endpoints
        if request.path.startswith("/api/"):
            return None

        # Apply CSRF for other requests
        return CsrfViewMiddleware().process_request(request)
