from django.contrib import admin
from django.urls import include, path
from django.views.generic import TemplateView
from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/", include("api.urls")),
    # Homepage route (fixes the empty-path 404)
    path("", TemplateView.as_view(template_name="homepage.html"), name="home"),
    # Expose registration pages under the 'registration' namespace so templates can
    # resolve names like `{% url 'registration:login_html' %}`.
    path("registration/", include(("api.registration_urls", "registration"), namespace="registration")),
]

# Serve media files in development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
