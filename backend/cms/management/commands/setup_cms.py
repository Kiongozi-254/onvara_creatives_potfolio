import json
import os
import uuid
from pathlib import Path
from django.core.management.base import BaseCommand
from django.conf import settings


class Command(BaseCommand):
    help = 'Setup initial CMS data files with sample content'
    
    def add_arguments(self, parser):
        parser.add_argument(
            '--reset',
            action='store_true',
            help='Reset all data files (will overwrite existing data)',
        )
    
    def handle(self, *args, **options):
        reset = options['reset']
        data_dir = Path(settings.JSON_DATA_DIR)
        data_dir.mkdir(exist_ok=True)
        
        self.stdout.write(self.style.SUCCESS('🚀 Setting up Onvara Creatives CMS...'))
        self.stdout.write('-' * 50)
        
        # Create or update homepage.json
        homepage_file = data_dir / 'homepage.json'
        if not homepage_file.exists() or reset:
            homepage_data = {
                "hero_title": "Welcome to Onvara Creatives",
                "hero_subtitle": "Graphic Design & Branding Solutions",
                "hero_image": "",
                "about_title": "About the Designer",
                "about_content": "Welcome to my creative portfolio. I specialize in creating compelling visual experiences that tell your brand's story. With years of experience in graphic design and branding, I help businesses establish a strong visual identity that resonates with their audience.",
                "featured_work": [
                    {
                        "id": "1",
                        "title": "EcoBrand Logo Design",
                        "image": "",
                        "description": "Sustainable brand identity for an eco-friendly startup",
                        "category": "Logo Design"
                    },
                    {
                        "id": "2",
                        "title": "TechCorp Website Redesign",
                        "image": "",
                        "description": "Modern website interface for a technology company",
                        "category": "Web Design"
                    }
                ],
                "stats": {
                    "projects_completed": "150+",
                    "happy_clients": "89+",
                    "years_experience": "5+"
                }
            }
            
            with open(homepage_file, 'w', encoding='utf-8') as f:
                json.dump(homepage_data, f, indent=2, ensure_ascii=False)
            
            action = "Created" if not homepage_file.exists() else "Reset"
            self.stdout.write(f"✅ {action} homepage.json")
        else:
            self.stdout.write("✅ homepage.json already exists (use --reset to overwrite)")
        
        # Create or update services.json
        services_file = data_dir / 'services.json'
        if not services_file.exists() or reset:
            services_data = [
                {
                    "id": str(uuid.uuid4())[:8],
                    "title": "Logo Design",
                    "description": "Custom logo creation that captures your brand identity and communicates your values effectively. I create memorable logos that stand out in today's competitive market.",
                    "icon": "",
                    "price_range": "$500 - $1,500",
                    "features": ["3 Unique Concepts", "Unlimited Revisions", "Source Files (AI, EPS, PDF, PNG)", "Color Variations", "Brand Guidelines Overview"],
                    "order": 1
                },
                {
                    "id": str(uuid.uuid4())[:8],
                    "title": "Brand Identity",
                    "description": "Complete brand guidelines and visual identity system that ensures consistency across all touchpoints. Establish a cohesive brand that tells your story.",
                    "icon": "",
                    "price_range": "$1,500 - $3,000",
                    "features": ["Complete Style Guide", "Color Palette", "Typography System", "Logo Variations", "Brand Assets", "Usage Guidelines"],
                    "order": 2
                },
                {
                    "id": str(uuid.uuid4())[:8],
                    "title": "Print Design",
                    "description": "Professional print materials that make a lasting impression. From business cards to brochures, I design print materials that get noticed.",
                    "icon": "",
                    "price_range": "$300 - $2,000",
                    "features": ["Business Cards", "Brochures & Flyers", "Letterheads", "Packaging Design", "Print-Ready Files", "Vendor Coordination"],
                    "order": 3
                }
            ]
            
            with open(services_file, 'w', encoding='utf-8') as f:
                json.dump(services_data, f, indent=2, ensure_ascii=False)
            
            action = "Created" if not services_file.exists() else "Reset"
            self.stdout.write(f"✅ {action} services.json (with 3 sample services)")
        else:
            self.stdout.write("✅ services.json already exists (use --reset to overwrite)")
        
        # Create or update blog_posts.json
        blog_file = data_dir / 'blog_posts.json'
        if not blog_file.exists() or reset:
            from datetime import datetime, timedelta
            
            blog_data = [
                {
                    "id": str(uuid.uuid4())[:8],
                    "title": "5 Design Trends for 2024",
                    "slug": "design-trends-2024",
                    "author": "Onvara Designer",
                    "content": "<h2>Embracing the Future of Design</h2><p>The design landscape is constantly evolving, and 2024 brings exciting new trends that blend technology with creativity...</p><p>From immersive 3D elements to sustainable design practices, this year is all about creating meaningful connections with your audience.</p>",
                    "excerpt": "Discover the top design trends shaping 2024 and learn how to incorporate them into your projects.",
                    "featured_image": "",
                    "publish_date": (datetime.now() - timedelta(days=5)).strftime("%Y-%m-%d"),
                    "updated_at": (datetime.now() - timedelta(days=5)).strftime("%Y-%m-%d"),
                    "status": "published",
                    "tags": ["design", "trends", "2024", "innovation"],
                    "meta_description": "Explore the top 5 design trends for 2024 that every graphic designer should know about."
                },
                {
                    "id": str(uuid.uuid4())[:8],
                    "title": "The Psychology of Color in Branding",
                    "slug": "psychology-color-branding",
                    "author": "Onvara Designer",
                    "content": "<h2>How Colors Influence Perception</h2><p>Colors are more than just visual elements; they evoke emotions and influence decisions...</p><p>Understanding color psychology can help you create brands that resonate deeply with your target audience.</p>",
                    "excerpt": "Learn how different colors affect consumer behavior and brand perception in our comprehensive guide.",
                    "featured_image": "",
                    "publish_date": (datetime.now() - timedelta(days=15)).strftime("%Y-%m-%d"),
                    "updated_at": (datetime.now() - timedelta(days=15)).strftime("%Y-%m-%d"),
                    "status": "published",
                    "tags": ["branding", "color", "psychology", "marketing"],
                    "meta_description": "Discover how color psychology impacts branding and consumer behavior in this detailed analysis."
                }
            ]
            
            with open(blog_file, 'w', encoding='utf-8') as f:
                json.dump(blog_data, f, indent=2, ensure_ascii=False)
            
            action = "Created" if not blog_file.exists() else "Reset"
            self.stdout.write(f"✅ {action} blog_posts.json (with 2 sample posts)")
        else:
            self.stdout.write("✅ blog_posts.json already exists (use --reset to overwrite)")
        
        # Create or update testimonials.json
        testimonials_file = data_dir / 'testimonials.json'
        if not testimonials_file.exists() or reset:
            from datetime import datetime, timedelta
            
            testimonials_data = [
                {
                    "id": str(uuid.uuid4())[:8],
                    "client_name": "Sarah Johnson",
                    "client_company": "EcoBrand Solutions",
                    "client_image": "",
                    "content": "Working with Onvara Creatives was a game-changer for our startup. The logo and brand identity perfectly captured our eco-friendly mission. Professional, creative, and delivered on time!",
                    "rating": 5,
                    "date": (datetime.now() - timedelta(days=30)).strftime("%Y-%m-%d"),
                    "project": "Brand Identity Package"
                },
                {
                    "id": str(uuid.uuid4())[:8],
                    "client_name": "Michael Chen",
                    "client_company": "TechCorp Inc.",
                    "client_image": "",
                    "content": "Outstanding work on our website redesign. The attention to detail and understanding of our target audience was impressive. Our conversion rates increased by 40% after the launch!",
                    "rating": 5,
                    "date": (datetime.now() - timedelta(days=45)).strftime("%Y-%m-%d"),
                    "project": "Website Redesign"
                },
                {
                    "id": str(uuid.uuid4())[:8],
                    "client_name": "Jessica Williams",
                    "client_company": "Boutique Studio",
                    "client_image": "",
                    "content": "The business cards and stationery design exceeded our expectations. Every client compliments our branding materials. Truly professional and creative work.",
                    "rating": 5,
                    "date": (datetime.now() - timedelta(days=60)).strftime("%Y-%m-%d"),
                    "project": "Print Design Package"
                }
            ]
            
            with open(testimonials_file, 'w', encoding='utf-8') as f:
                json.dump(testimonials_data, f, indent=2, ensure_ascii=False)
            
            action = "Created" if not testimonials_file.exists() else "Reset"
            self.stdout.write(f"✅ {action} testimonials.json (with 3 sample testimonials)")
        else:
            self.stdout.write("✅ testimonials.json already exists (use --reset to overwrite)")
        
        # Create or update contact_messages.json
        contact_file = data_dir / 'contact_messages.json'
        if not contact_file.exists() or reset:
            contact_data = []
            
            with open(contact_file, 'w', encoding='utf-8') as f:
                json.dump(contact_data, f, indent=2, ensure_ascii=False)
            
            action = "Created" if not contact_file.exists() else "Reset"
            self.stdout.write(f"✅ {action} contact_messages.json")
        else:
            self.stdout.write("✅ contact_messages.json already exists (use --reset to overwrite)")
        
        # Create or update user_roles.json
        roles_file = data_dir / 'user_roles.json'
        if not roles_file.exists() or reset:
            roles_data = {}
            
            with open(roles_file, 'w', encoding='utf-8') as f:
                json.dump(roles_data, f, indent=2, ensure_ascii=False)
            
            action = "Created" if not roles_file.exists() else "Reset"
            self.stdout.write(f"✅ {action} user_roles.json")
        else:
            self.stdout.write("✅ user_roles.json already exists (use --reset to overwrite)")
        
        self.stdout.write('-' * 50)
        self.stdout.write(self.style.SUCCESS('🎉 CMS data setup completed!'))
        self.stdout.write('')
        self.stdout.write(self.style.WARNING('Next steps:'))
        self.stdout.write('1. Run migrations: python manage.py migrate')
        self.stdout.write('2. Create superuser: python manage.py createsuperuser')
        self.stdout.write('3. Start server: python manage.py runserver')
        self.stdout.write('4. Access admin: http://localhost:8000/admin/login/')
        self.stdout.write('')
        self.stdout.write('To reset all data, run: python manage.py setup_cms --reset')