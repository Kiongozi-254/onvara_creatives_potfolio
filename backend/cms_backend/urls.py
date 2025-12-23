from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from cms import views
urlpatterns = [
    # Your custom CMS admin - all URLs under /admin/
    path('admin/', include('cms.urls')),

    # API endpoints
    path('api/homepage/', views.api_homepage, name='api_homepage'),
    path('api/services/', views.api_services, name='api_services'),
    path('api/testimonials/', views.api_testimonials, name='api_testimonials'),
    path('api/blog/', views.api_blog, name='api_blog'), 
    path('api/blog/<slug:slug>/', views.api_blog_detail, name='api_blog_detail'),
    path('api/contact/', views.api_contact, name='api_contact'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)