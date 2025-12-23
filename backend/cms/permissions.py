from functools import wraps
from django.http import JsonResponse
from django.contrib.auth.decorators import user_passes_test
import json

class UserRoleManager:
    """Simple role management using JSON file"""
    
    @staticmethod
    def get_user_role(username):
        """Get user role from JSON"""
        try:
            with open('data/user_roles.json', 'r') as f:
                roles = json.load(f)
                return roles.get(username, 'editor')
        except:
            return 'editor'
    
    @staticmethod
    def set_user_role(username, role):
        """Set user role"""
        try:
            with open('data/user_roles.json', 'r') as f:
                roles = json.load(f)
        except:
            roles = {}
        
        roles[username] = role
        
        with open('data/user_roles.json', 'w') as f:
            json.dump(roles, f, indent=2)

def role_required(required_role):
    """Decorator to check user role"""
    def decorator(view_func):
        @wraps(view_func)
        def _wrapped_view(request, *args, **kwargs):
            if not request.user.is_authenticated:
                return JsonResponse({'error': 'Authentication required'}, status=401)
            
            user_role = UserRoleManager.get_user_role(request.user.username)
            
            if user_role != required_role and user_role != 'admin':
                return JsonResponse({'error': 'Insufficient permissions'}, status=403)
            
            return view_func(request, *args, **kwargs)
        return _wrapped_view
    return decorator

def admin_required(view_func):
    """Require admin role"""
    return role_required('admin')(view_func)

def editor_required(view_func):
    """Require editor or admin role"""
    @wraps(view_func)
    def _wrapped_view(request, *args, **kwargs):
        if not request.user.is_authenticated:
            return JsonResponse({'error': 'Authentication required'}, status=401)
        
        user_role = UserRoleManager.get_user_role(request.user.username)
        
        if user_role not in ['admin', 'editor']:
            return JsonResponse({'error': 'Insufficient permissions'}, status=403)
        
        return view_func(request, *args, **kwargs)
    return _wrapped_view