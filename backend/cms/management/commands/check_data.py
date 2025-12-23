import json
from pathlib import Path
from django.core.management.base import BaseCommand
from django.conf import settings

class Command(BaseCommand):
    help = 'Check the status of CMS data files'
    
    def handle(self, *args, **options):
        data_dir = Path(settings.JSON_DATA_DIR)
        
        self.stdout.write(self.style.SUCCESS('📊 CMS Data Files Status:'))
        self.stdout.write('=' * 50)
        
        files_to_check = [
            'homepage.json',
            'services.json',
            'blog_posts.json',
            'testimonials.json',
            'contact_messages.json',
            'user_roles.json'
        ]
        
        for filename in files_to_check:
            filepath = data_dir / filename
            if filepath.exists():
                try:
                    with open(filepath, 'r', encoding='utf-8') as f:
                        data = json.load(f)
                    
                    if filename == 'homepage.json':
                        count = len(data) if isinstance(data, dict) else 'N/A'
                    elif filename in ['services.json', 'blog_posts.json', 'testimonials.json', 'contact_messages.json']:
                        count = len(data) if isinstance(data, list) else 'N/A'
                    else:
                        count = 'N/A'
                    
                    self.stdout.write(f"✅ {filename}")
                    self.stdout.write(f"   Size: {filepath.stat().st_size} bytes")
                    self.stdout.write(f"   Items: {count}")
                    
                except json.JSONDecodeError:
                    self.stdout.write(self.style.ERROR(f"❌ {filename} - Invalid JSON"))
                except Exception as e:
                    self.stdout.write(self.style.ERROR(f"❌ {filename} - Error: {e}"))
            else:
                self.stdout.write(self.style.WARNING(f"⚠️  {filename} - Missing"))
            
            self.stdout.write('')
        
        self.stdout.write('=' * 50)
        self.stdout.write(self.style.SUCCESS(f'Data directory: {data_dir}'))