import os

class Config:
    """Application configuration."""
    BASE_DIR = os.path.abspath(os.path.dirname(__file__))

    # Content directories
    CONTENT_DIRS = {
        'experiences': os.path.join(BASE_DIR, 'content', 'experiences'),
        'formations': os.path.join(BASE_DIR, 'content', 'formations'),
        'projects': os.path.join(BASE_DIR, 'content', 'projects')
    }

    # Site metadata
    SITE_NAME = "Danaradj S"
    SITE_TAGLINE = "Data Engineer | Portfolio"
