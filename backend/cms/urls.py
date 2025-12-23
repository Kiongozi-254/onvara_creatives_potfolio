from django.urls import path
from . import views

urlpatterns = [

    # Admin authentication
    path('login/', views.admin_login_view, name='admin_login'),
    path('logout/', views.admin_logout_view, name='admin_logout'),
    
    # Admin pages
    path('dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('homepage/', views.edit_homepage, name='edit_homepage'),
    path('services/', views.edit_services, name='edit_services'),
    path('blog/', views.edit_blog, name='edit_blog'),
    path('testimonials/', views.edit_testimonials, name='edit_testimonials'),

    # Service CRUD operations
    path('services/add/', views.add_service, name='add_service'),
    path('services/edit/', views.edit_service, name='edit_service'),
    path('services/delete/', views.delete_service, name='delete_service'),

    # Blog CRUD operations 
    path('blog/add/', views.add_blog_post, name='add_blog_post'),
    path('blog/edit/', views.edit_blog_post, name='edit_blog_post'),
    path('blog/delete/', views.delete_blog_post, name='delete_blog_post'),

    # Testimonial CRUD operations 
    path('testimonials/add/', views.add_testimonial, name='add_testimonial'),
    path('testimonials/edit/', views.edit_testimonial, name='edit_testimonial'),
    path('testimonials/delete/', views.delete_testimonial, name='delete_testimonial'),

    # Contact messages
    path('contacts/', views.view_contacts, name='view_contacts'),
    path('contacts/mark-read/', views.mark_message_read, name='mark_message_read'),
    path('contacts/mark-replied/', views.mark_message_replied, name='mark_message_replied'),
    path('contacts/mark-all-read/', views.mark_all_read, name='mark_all_read'),
    path('contacts/delete/', views.delete_message, name='delete_message'),
]