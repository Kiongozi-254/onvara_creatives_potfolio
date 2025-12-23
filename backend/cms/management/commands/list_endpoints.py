from django.core.management.base import BaseCommand
from django.urls import get_resolver

class Command(BaseCommand):
    help = 'List all available API endpoints'
    
    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS('🌐 Available API Endpoints:'))
        self.stdout.write('=' * 50)
        
        resolver = get_resolver()
        url_patterns = resolver.url_patterns
        
        for pattern in url_patterns:
            if hasattr(pattern, 'url_patterns'):  # include pattern
                for p in pattern.url_patterns:
                    self._print_pattern(p, pattern.pattern)
            else:  # regular pattern
                self._print_pattern(pattern)
    
    def _print_pattern(self, pattern, prefix=''):
        if hasattr(pattern, 'pattern'):
            full_pattern = f"{prefix}{pattern.pattern}"
            self.stdout.write(f"🔗 {full_pattern}")
            if hasattr(pattern, 'name') and pattern.name:
                self.stdout.write(f"   Name: {pattern.name}")
            self.stdout.write(f"   View: {pattern.callback.__module__}.{pattern.callback.__name__}")
            self.stdout.write('')