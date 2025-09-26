import os

class Config:
    SECRET_KEY = 'e9a8b5a9f13d48d7c3f1f2a472e4035b'
    SQLALCHEMY_DATABASE_URI = 'sqlite:///geotrack.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    UPLOAD_FOLDER = os.path.join('app', 'static', 'uploads')
    OPENCAGE_API_KEY = os.getenv('OPENCAGE_API_KEY', '')


# Also expose variables at module level for Flask's from_pyfile loader
SECRET_KEY = 'e9a8b5a9f13d48d7c3f1f2a472e4035b'
SQLALCHEMY_DATABASE_URI = 'sqlite:///geotrack.db'
SQLALCHEMY_TRACK_MODIFICATIONS = False
UPLOAD_FOLDER = os.path.join('app', 'static', 'uploads')
OPENCAGE_API_KEY = os.getenv('OPENCAGE_API_KEY', '')
