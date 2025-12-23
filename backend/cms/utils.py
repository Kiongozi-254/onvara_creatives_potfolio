import json
import os
import uuid
from datetime import datetime
from django.conf import settings
import cloudinary
import cloudinary.uploader
import cloudinary.api

cloudinary.config(
    cloud_name=settings.CLOUDINARY_CLOUD_NAME,
    api_key=settings.CLOUDINARY_API_KEY,
    api_secret=settings.CLOUDINARY_API_SECRET
)

class JSONDataManager:
    @staticmethod
    def get_file_path(filename):
        """Get full path for JSON file"""
        return os.path.join(settings.JSON_DATA_DIR, filename)
    
    @staticmethod
    def load_data(filename, default=None):
        """Load data from JSON file"""
        filepath = JSONDataManager.get_file_path(filename)
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                return json.load(f)
        except FileNotFoundError:
            return default if default is not None else []
        except json.JSONDecodeError:
            return default if default is not None else []
    
    @staticmethod
    def save_data(filename, data):
        """Save data to JSON file"""
        filepath = JSONDataManager.get_file_path(filename)
        os.makedirs(os.path.dirname(filepath), exist_ok=True)
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False, default=str)
    
    @staticmethod
    def generate_id():
        """Generate unique ID"""
        return str(uuid.uuid4().int)[:8]
    
    @staticmethod
    def format_date(date_obj=None):
        """Format date to string"""
        if date_obj is None:
            date_obj = datetime.now()
        return date_obj.isoformat()

class ImageUploader:
    @staticmethod
    def upload_image(image_file, folder="onvara_portfolio"):
        """Upload image to Cloudinary"""
        try:
            # Save temp file
            temp_path = os.path.join(settings.MEDIA_ROOT, 'temp', image_file.name)
            os.makedirs(os.path.dirname(temp_path), exist_ok=True)
            
            with open(temp_path, 'wb+') as destination:
                for chunk in image_file.chunks():
                    destination.write(chunk)
            
            # Upload to Cloudinary
            upload_result = cloudinary.uploader.upload(
                temp_path,
                folder=folder,
                resource_type="image"
            )
            
            # Clean up temp file
            os.remove(temp_path)
            
            return {
                'success': True,
                'url': upload_result['secure_url'],
                'public_id': upload_result['public_id']
            }
        except Exception as e:
            return {
                'success': False,
                'error': str(e)
            }
    
    @staticmethod
    def delete_image(public_id):
        """Delete image from Cloudinary"""
        try:
            result = cloudinary.uploader.destroy(public_id)
            return result.get('result') == 'ok'
        except:
            return False