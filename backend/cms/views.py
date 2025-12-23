"""
Views for the CMS application.
"""
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse, HttpResponse
from django.contrib.auth import login, logout
from django.views.decorators.csrf import csrf_exempt
import json
from .utils import JSONDataManager
from django.contrib import messages
from datetime import datetime
import re
from django.core.validators import validate_email
from django.core.exceptions import ValidationError
from django.core.mail import send_mail
from django.conf import settings

# ============ ADMIN PAGES ============

def admin_login_view(request):
    """Admin login page"""
    if request.user.is_authenticated:
        return redirect('admin_dashboard')
    
    if request.method == 'POST':
        # Handle login via Django's authentication
        from django.contrib.auth import authenticate
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            return redirect('admin_dashboard')
    
    return render(request, 'admin/login.html')

@login_required
def admin_dashboard(request):
    """Admin dashboard"""
    # Get data counts for dashboard
    services = JSONDataManager.load_data('services.json', [])
    blog_posts = JSONDataManager.load_data('blog_posts.json', [])
    testimonials = JSONDataManager.load_data('testimonials.json', [])
    contact_messages = JSONDataManager.load_data('contact_messages.json', [])
    
    context = {
        'services_count': len(services),
        'blog_posts_count': len(blog_posts),
        'testimonials_count': len(testimonials),
        'contact_messages_count': len(contact_messages),
    }
    return render(request, 'admin/dashboard.html', context)

@login_required
def admin_logout_view(request):
    """Admin logout"""
    logout(request)
    return redirect('admin_login')

@login_required
def edit_homepage(request):
    """Edit homepage content"""
    if request.method == 'POST':
        data = request.POST.dict()
        JSONDataManager.save_data('homepage.json', data)
        return redirect('edit_homepage')
    
    homepage_data = JSONDataManager.load_data('homepage.json', {})
    return render(request, 'admin/edit_homepage.html', {'data': homepage_data})

# @login_required
# def edit_services(request):
#     """Manage services"""
#     services = JSONDataManager.load_data('services.json', [])
#     return render(request, 'admin/edit_services.html', {'services': services})


@login_required
def edit_services(request):
    """Manage services - display list"""
    services = JSONDataManager.load_data('services.json', [])
    # Sort services by order
    services.sort(key=lambda x: x.get('order', 999))
    return render(request, 'admin/edit_services.html', {'services': services})

@login_required
def add_service(request):
    """Add a new service"""
    if request.method == 'POST':
        try:
            services = JSONDataManager.load_data('services.json', [])
            
            # Generate a unique ID
            import uuid
            service_id = str(uuid.uuid4())[:8]
            
            # Process features (split by newline)
            features_text = request.POST.get('features', '')
            features = [f.strip() for f in features_text.split('\n') if f.strip()]
            
            new_service = {
                'id': service_id,
                'title': request.POST.get('title', '').strip(),
                'description': request.POST.get('description', '').strip(),
                'price_range': request.POST.get('price_range', '').strip(),
                'features': features,
                'order': int(request.POST.get('order', 1)),
                'icon': ''  # Empty for now, will add image upload later
            }
            
            services.append(new_service)
            JSONDataManager.save_data('services.json', services)
            
            messages.success(request, f'Service "{new_service["title"]}" added successfully!')
        except Exception as e:
            messages.error(request, f'Error adding service: {str(e)}')
    
    return redirect('edit_services')

@login_required
def edit_service(request):
    """Edit an existing service"""
    if request.method == 'POST':
        try:
            service_id = request.POST.get('service_id')
            services = JSONDataManager.load_data('services.json', [])
            
            # Find and update the service
            for i, service in enumerate(services):
                if service.get('id') == service_id:
                    # Process features
                    features_text = request.POST.get('features', '')
                    features = [f.strip() for f in features_text.split('\n') if f.strip()]
                    
                    services[i] = {
                        'id': service_id,
                        'title': request.POST.get('title', '').strip(),
                        'description': request.POST.get('description', '').strip(),
                        'price_range': request.POST.get('price_range', '').strip(),
                        'features': features,
                        'order': int(request.POST.get('order', 1)),
                        'icon': service.get('icon', '')  # Keep existing icon
                    }
                    
                    JSONDataManager.save_data('services.json', services)
                    messages.success(request, f'Service updated successfully!')
                    break
            else:
                messages.error(request, 'Service not found')
                
        except Exception as e:
            messages.error(request, f'Error updating service: {str(e)}')
    
    return redirect('edit_services')

@login_required
def delete_service(request):
    """Delete a service"""
    if request.method == 'POST':
        try:
            service_id = request.POST.get('service_id')
            services = JSONDataManager.load_data('services.json', [])
            
            # Find service title for message
            service_title = ''
            for service in services:
                if service.get('id') == service_id:
                    service_title = service.get('title', '')
                    break
            
            # Remove the service
            services = [s for s in services if s.get('id') != service_id]
            JSONDataManager.save_data('services.json', services)
            
            messages.success(request, f'Service "{service_title}" deleted successfully!')
        except Exception as e:
            messages.error(request, f'Error deleting service: {str(e)}')
    
    return redirect('edit_services')


@login_required
def edit_blog(request):
    """Manage blog posts - display list"""
    blog_posts = JSONDataManager.load_data('blog_posts.json', [])
    
    # Sort by publish date (newest first)
    blog_posts.sort(key=lambda x: x.get('publish_date', ''), reverse=True)
    
    # Count published vs draft
    published_count = sum(1 for post in blog_posts if post.get('status') == 'published')
    draft_count = len(blog_posts) - published_count
    
    # Get today's date for default in forms
    today = datetime.now().strftime('%Y-%m-%d')
    
    context = {
        'blog_posts': blog_posts,
        'published_count': published_count,
        'draft_count': draft_count,
        'today': today,
    }
    return render(request, 'admin/edit_blog.html', context)

@login_required
def add_blog_post(request):
    """Add a new blog post"""
    if request.method == 'POST':
        try:
            blog_posts = JSONDataManager.load_data('blog_posts.json', [])
            
            # Generate a unique ID
            import uuid
            post_id = str(uuid.uuid4())[:8]
            
            # Process tags (comma-separated to list)
            tags_text = request.POST.get('tags', '')
            tags = [tag.strip() for tag in tags_text.split(',') if tag.strip()]
            
            # Generate slug if empty
            slug = request.POST.get('slug', '').strip()
            if not slug:
                title = request.POST.get('title', '')
                slug = re.sub(r'[^\w\s-]', '', title.lower())
                slug = re.sub(r'[-\s]+', '-', slug).strip('-')
            
            new_post = {
                'id': post_id,
                'title': request.POST.get('title', '').strip(),
                'slug': slug,
                'author': request.POST.get('author', '').strip(),
                'content': request.POST.get('content', '').strip(),
                'excerpt': request.POST.get('excerpt', '').strip(),
                'featured_image': '',  # Empty for now
                'publish_date': request.POST.get('publish_date', datetime.now().strftime('%Y-%m-%d')),
                'updated_at': datetime.now().strftime('%Y-%m-%d'),
                'status': request.POST.get('status', 'draft'),
                'tags': tags,
                'meta_description': request.POST.get('meta_description', '').strip()[:160]
            }
            
            blog_posts.append(new_post)
            JSONDataManager.save_data('blog_posts.json', blog_posts)
            
            messages.success(request, f'Blog post "{new_post["title"]}" added successfully!')
        except Exception as e:
            messages.error(request, f'Error adding blog post: {str(e)}')
    
    return redirect('edit_blog')

@login_required
def edit_blog_post(request):
    """Edit an existing blog post"""
    if request.method == 'POST':
        try:
            post_id = request.POST.get('post_id')
            blog_posts = JSONDataManager.load_data('blog_posts.json', [])
            
            # Find and update the post
            for i, post in enumerate(blog_posts):
                if post.get('id') == post_id:
                    # Process tags
                    tags_text = request.POST.get('tags', '')
                    tags = [tag.strip() for tag in tags_text.split(',') if tag.strip()]
                    
                    # Generate slug if empty
                    slug = request.POST.get('slug', '').strip()
                    if not slug:
                        title = request.POST.get('title', '')
                        slug = re.sub(r'[^\w\s-]', '', title.lower())
                        slug = re.sub(r'[-\s]+', '-', slug).strip('-')
                    
                    blog_posts[i] = {
                        'id': post_id,
                        'title': request.POST.get('title', '').strip(),
                        'slug': slug,
                        'author': request.POST.get('author', '').strip(),
                        'content': request.POST.get('content', '').strip(),
                        'excerpt': request.POST.get('excerpt', '').strip(),
                        'featured_image': post.get('featured_image', ''),  # Keep existing image
                        'publish_date': request.POST.get('publish_date', ''),
                        'updated_at': datetime.now().strftime('%Y-%m-%d'),
                        'status': request.POST.get('status', 'draft'),
                        'tags': tags,
                        'meta_description': request.POST.get('meta_description', '').strip()[:160]
                    }
                    
                    JSONDataManager.save_data('blog_posts.json', blog_posts)
                    messages.success(request, f'Blog post updated successfully!')
                    break
            else:
                messages.error(request, 'Blog post not found')
                
        except Exception as e:
            messages.error(request, f'Error updating blog post: {str(e)}')
    
    return redirect('edit_blog')

@login_required
def delete_blog_post(request):
    """Delete a blog post"""
    if request.method == 'POST':
        try:
            post_id = request.POST.get('post_id')
            blog_posts = JSONDataManager.load_data('blog_posts.json', [])
            
            # Find post title for message
            post_title = ''
            for post in blog_posts:
                if post.get('id') == post_id:
                    post_title = post.get('title', '')
                    break
            
            # Remove the post
            blog_posts = [p for p in blog_posts if p.get('id') != post_id]
            JSONDataManager.save_data('blog_posts.json', blog_posts)
            
            messages.success(request, f'Blog post "{post_title}" deleted successfully!')
        except Exception as e:
            messages.error(request, f'Error deleting blog post: {str(e)}')
    
    return redirect('edit_blog')


@login_required
def edit_testimonials(request):
    """Manage testimonials - display list"""
    testimonials = JSONDataManager.load_data('testimonials.json', [])
    
    # Sort by date (newest first)
    testimonials.sort(key=lambda x: x.get('date', ''), reverse=True)
    
    # Calculate average rating
    if testimonials:
        total_rating = sum(t.get('rating', 0) for t in testimonials)
        avg_rating = total_rating / len(testimonials)
    else:
        avg_rating = 0
    
    # Get today's date for default in forms
    from datetime import datetime
    today = datetime.now().strftime('%Y-%m-%d')
    
    context = {
        'testimonials': testimonials,
        'avg_rating': avg_rating,
        'today': today,
    }
    return render(request, 'admin/edit_testimonials.html', context)

@login_required
def add_testimonial(request):
    """Add a new testimonial"""
    if request.method == 'POST':
        try:
            testimonials = JSONDataManager.load_data('testimonials.json', [])
            
            # Generate a unique ID
            import uuid
            testimonial_id = str(uuid.uuid4())[:8]
            
            new_testimonial = {
                'id': testimonial_id,
                'client_name': request.POST.get('client_name', '').strip(),
                'client_company': request.POST.get('client_company', '').strip(),
                'client_image': request.POST.get('client_image', '').strip(),
                'content': request.POST.get('content', '').strip(),
                'rating': int(request.POST.get('rating', 5)),
                'date': request.POST.get('date', ''),
                'project': request.POST.get('project', '').strip(),
            }
            
            testimonials.append(new_testimonial)
            JSONDataManager.save_data('testimonials.json', testimonials)
            
            messages.success(request, f'Testimonial from {new_testimonial["client_name"]} added successfully!')
        except Exception as e:
            messages.error(request, f'Error adding testimonial: {str(e)}')
    
    return redirect('edit_testimonials')

@login_required
def edit_testimonial(request):
    """Edit an existing testimonial"""
    if request.method == 'POST':
        try:
            testimonial_id = request.POST.get('testimonial_id')
            testimonials = JSONDataManager.load_data('testimonials.json', [])
            
            # Find and update the testimonial
            for i, testimonial in enumerate(testimonials):
                if testimonial.get('id') == testimonial_id:
                    testimonials[i] = {
                        'id': testimonial_id,
                        'client_name': request.POST.get('client_name', '').strip(),
                        'client_company': request.POST.get('client_company', '').strip(),
                        'client_image': request.POST.get('client_image', '').strip(),
                        'content': request.POST.get('content', '').strip(),
                        'rating': int(request.POST.get('rating', 5)),
                        'date': request.POST.get('date', ''),
                        'project': request.POST.get('project', '').strip(),
                    }
                    
                    JSONDataManager.save_data('testimonials.json', testimonials)
                    messages.success(request, f'Testimonial updated successfully!')
                    break
            else:
                messages.error(request, 'Testimonial not found')
                
        except Exception as e:
            messages.error(request, f'Error updating testimonial: {str(e)}')
    
    return redirect('edit_testimonials')

@login_required
def delete_testimonial(request):
    """Delete a testimonial"""
    if request.method == 'POST':
        try:
            testimonial_id = request.POST.get('testimonial_id')
            testimonials = JSONDataManager.load_data('testimonials.json', [])
            
            # Find testimonial name for message
            client_name = ''
            for testimonial in testimonials:
                if testimonial.get('id') == testimonial_id:
                    client_name = testimonial.get('client_name', '')
                    break
            
            # Remove the testimonial
            testimonials = [t for t in testimonials if t.get('id') != testimonial_id]
            JSONDataManager.save_data('testimonials.json', testimonials)
            
            messages.success(request, f'Testimonial from {client_name} deleted successfully!')
        except Exception as e:
            messages.error(request, f'Error deleting testimonial: {str(e)}')
    
    return redirect('edit_testimonials')

@login_required
def view_contacts(request):
    """View contact messages in admin"""
    messages_list = JSONDataManager.load_data('contact_messages.json', [])
    
    # Sort by date (newest first)
    messages_list.sort(key=lambda x: x.get('received_at', ''), reverse=True)
    
    # Filter by status if requested
    status_filter = request.GET.get('status')
    if status_filter:
        messages_list = [msg for msg in messages_list if msg.get('status') == status_filter]
    
    # Count by status
    all_messages = JSONDataManager.load_data('contact_messages.json', [])
    unread_count = sum(1 for msg in all_messages if msg.get('status') == 'unread')
    read_count = sum(1 for msg in all_messages if msg.get('status') == 'read')
    replied_count = sum(1 for msg in all_messages if msg.get('status') == 'replied')
    
    context = {
        'messages': messages_list,
        'unread_count': unread_count,
        'read_count': read_count,
        'replied_count': replied_count,
        'active_filter': status_filter,
    }
    return render(request, 'admin/view_contacts.html', context)

@login_required
def mark_message_read(request):
    """Mark a message as read"""
    if request.method == 'POST':
        try:
            message_id = request.POST.get('message_id')
            messages = JSONDataManager.load_data('contact_messages.json', [])
            
            for i, msg in enumerate(messages):
                if msg.get('id') == message_id:
                    messages[i]['status'] = 'read'
                    JSONDataManager.save_data('contact_messages.json', messages)
                    messages.success(request, 'Message marked as read')
                    break
        except Exception as e:
            messages.error(request, f'Error: {str(e)}')
    
    return redirect('view_contacts')

@login_required
def mark_message_replied(request):
    """Mark a message as replied"""
    if request.method == 'POST':
        try:
            message_id = request.POST.get('message_id')
            messages = JSONDataManager.load_data('contact_messages.json', [])
            
            for i, msg in enumerate(messages):
                if msg.get('id') == message_id:
                    messages[i]['status'] = 'replied'
                    JSONDataManager.save_data('contact_messages.json', messages)
                    messages.success(request, 'Message marked as replied')
                    break
        except Exception as e:
            messages.error(request, f'Error: {str(e)}')
    
    return redirect('view_contacts')

@login_required
def mark_all_read(request):
    """Mark all messages as read"""
    if request.method == 'POST':
        try:
            messages = JSONDataManager.load_data('contact_messages.json', [])
            for i, msg in enumerate(messages):
                if msg.get('status') == 'unread':
                    messages[i]['status'] = 'read'
            JSONDataManager.save_data('contact_messages.json', messages)
            return JsonResponse({'success': True})
        except Exception as e:
            return JsonResponse({'success': False, 'error': str(e)})
    
    return JsonResponse({'error': 'Method not allowed'}, status=405)

@login_required
def delete_message(request):
    """Delete a contact message"""
    if request.method == 'POST':
        try:
            message_id = request.POST.get('message_id')
            messages = JSONDataManager.load_data('contact_messages.json', [])
            
            # Find message name for confirmation
            message_name = ''
            for msg in messages:
                if msg.get('id') == message_id:
                    message_name = msg.get('name', '')
                    break
            
            # Remove the message
            messages = [msg for msg in messages if msg.get('id') != message_id]
            JSONDataManager.save_data('contact_messages.json', messages)
            
            messages.success(request, f'Message from {message_name} deleted')
        except Exception as e:
            messages.error(request, f'Error deleting message: {str(e)}')
    
    return redirect('view_contacts')

@csrf_exempt
def api_contact(request):
    """Handle contact form submissions"""
    if request.method != 'POST':
        return JsonResponse({'error': 'Method not allowed'}, status=405)
    
    try:
        # Parse JSON data
        data = json.loads(request.body)
        
        # Basic spam protection - honeypot field
        if data.get('website') or data.get('honeypot'):
            return JsonResponse({'success': True, 'message': 'Message received'})  # Silent fail for bots
        
        # Validate required fields
        required_fields = ['name', 'email', 'message']
        for field in required_fields:
            if not data.get(field) or not data.get(field).strip():
                return JsonResponse({'error': f'{field} is required'}, status=400)
        
        # Validate email
        try:
            validate_email(data['email'])
        except ValidationError:
            return JsonResponse({'error': 'Invalid email address'}, status=400)
        
        # Basic spam detection
        message = data['message'].lower()
        spam_keywords = ['http://', 'https://', 'www.', '.com/', 'buy now', 'click here', 'viagra', 'casino']
        if any(keyword in message for keyword in spam_keywords) and len(message) < 20:
            return JsonResponse({'error': 'Message appears to be spam'}, status=400)
        
        # Load existing messages
        messages = JSONDataManager.load_data('contact_messages.json', [])
        
        # Create new message
        new_message = {
            'id': JSONDataManager.generate_id(),
            'name': data['name'].strip(),
            'email': data['email'].strip(),
            'phone': data.get('phone', '').strip(),
            'subject': data.get('subject', 'Contact Form Submission').strip(),
            'message': data['message'].strip(),
            'received_at': JSONDataManager.format_date(),
            'status': 'unread',
            'ip_address': request.META.get('REMOTE_ADDR', ''),
            'user_agent': request.META.get('HTTP_USER_AGENT', '')[:200]
        }
        
        # Save to JSON
        messages.append(new_message)
        JSONDataManager.save_data('contact_messages.json', messages)
        
        # Send email notification
        email_sent = False
        try:
            subject = f"New Contact Message: {new_message['subject']}"
            message_body = f"""
New contact form submission from {new_message['name']}:

Name: {new_message['name']}
Email: {new_message['email']}
Phone: {new_message.get('phone', 'Not provided')}
Subject: {new_message['subject']}
Message: {new_message['message']}

Received: {new_message['received_at']}
IP Address: {new_message['ip_address']}

---
This message was sent via Onvara Creatives contact form.
            """.strip()
            
            send_mail(
                subject=subject,
                message=message_body,
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[settings.EMAIL_HOST_USER],
                fail_silently=True,
            )
            email_sent = True
        except Exception as e:
            print(f"Email sending failed: {e}")
        
        return JsonResponse({
            'success': True,
            'message': 'Message sent successfully',
            'email_sent': email_sent,
            'message_id': new_message['id']
        })
        
    except json.JSONDecodeError:
        return JsonResponse({'error': 'Invalid JSON data'}, status=400)
    except Exception as e:
        return JsonResponse({'error': f'Server error: {str(e)}'}, status=500)

# ============ BASIC API ENDPOINTS ============

@csrf_exempt
def api_homepage(request):
    """Public API: Get homepage data"""
    data = JSONDataManager.load_data('homepage.json', {})
    return JsonResponse(data)

# @csrf_exempt
# def api_services(request):
#     """Public API: Get services"""
#     data = JSONDataManager.load_data('services.json', [])
#     return JsonResponse({'services': data})

@csrf_exempt
def api_services(request):
    """Public API: Get services"""
    try:
        data = JSONDataManager.load_data('services.json', [])
        # Sort by order for consistent display
        data.sort(key=lambda x: x.get('order', 999))
        return JsonResponse({'services': data})
    except Exception as e:
        return JsonResponse({'error': str(e), 'services': []}, status=500)

@csrf_exempt
def api_testimonials(request):
    """Public API: Get testimonials"""
    data = JSONDataManager.load_data('testimonials.json', [])
    return JsonResponse({'testimonials': data})

# ============ ADMIN API ENDPOINTS ============

@csrf_exempt
@login_required
def admin_api_homepage(request):
    """Admin API: Update homepage"""
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            JSONDataManager.save_data('homepage.json', data)
            return JsonResponse({'success': True})
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=400)
    return JsonResponse({'error': 'Method not allowed'}, status=405)


@csrf_exempt
def api_blog(request):
    """Public API: Get blog posts (only published)"""
    try:
        data = JSONDataManager.load_data('blog_posts.json', [])
        # Only return published posts, sorted by date (newest first)
        published_posts = [post for post in data if post.get('status') == 'published']
        published_posts.sort(key=lambda x: x.get('publish_date', ''), reverse=True)
        return JsonResponse({'posts': published_posts})
    except Exception as e:
        return JsonResponse({'error': str(e), 'posts': []}, status=500)

@csrf_exempt
def api_blog_detail(request, slug):
    """Public API: Get single blog post by slug"""
    try:
        data = JSONDataManager.load_data('blog_posts.json', [])
        post = next((p for p in data if p.get('slug') == slug and p.get('status') == 'published'), None)
        if post:
            return JsonResponse(post)
        return JsonResponse({'error': 'Post not found'}, status=404)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)

@csrf_exempt
def api_testimonials(request):
    """Public API: Get testimonials"""
    try:
        data = JSONDataManager.load_data('testimonials.json', [])
        # Sort by date (newest first)
        data.sort(key=lambda x: x.get('date', ''), reverse=True)
        return JsonResponse({'testimonials': data})
    except Exception as e:
        return JsonResponse({'error': str(e), 'testimonials': []}, status=500)