import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))
IS_PRODUCTION = os.environ.get('APP_ENV', 'development').lower() == 'production'
SECRET_KEY = os.environ.get('SECRET_KEY')

if IS_PRODUCTION and not SECRET_KEY:
    raise RuntimeError('SECRET_KEY must be configured in production.')

class Config:
    APP_ENV = 'production' if IS_PRODUCTION else 'development'
    SECRET_KEY = SECRET_KEY or 'development-only-secret-key'
    SQLALCHEMY_DATABASE_URI = f'sqlite:///{os.path.join(BASE_DIR, "database.db")}'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    UPLOAD_FOLDER = os.path.join(BASE_DIR, 'static', 'uploads')
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB max upload
    ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'webp'}
    ADMIN_USERNAME = os.environ.get(
        'ADMIN_USERNAME', '' if IS_PRODUCTION else 'admin'
    )
    ADMIN_PASSWORD = os.environ.get(
        'ADMIN_PASSWORD', '' if IS_PRODUCTION else 'admin123'
    )

    # Department mapping for auto-routing
    DEPARTMENTS = {
        'pothole': 'Roads & Infrastructure Department',
        'garbage': 'Sanitation Department',
        'streetlight': 'Electrical Department',
        'water_leakage': 'Water Supply Department',
        'graffiti': 'Urban Beautification Department',
        'broken_sidewalk': 'Roads & Infrastructure Department',
        'illegal_dumping': 'Sanitation Department',
        'drainage': 'Public Works Department',
        'traffic_signal': 'Traffic Management Department',
        'other': 'General Municipal Office'
    }

    # Priority score thresholds
    PRIORITY_HIGH = 70
    PRIORITY_MEDIUM = 40