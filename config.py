"""
Axulo Inc - Configuration Module
Library Management System
"""

import os
from datetime import timedelta


class Config:
    """Axulo Library System Configuration"""
    
    # System Configuration
    SYSTEM_NAME = "Axulo Digital Library"
    VERSION = "1.0.0"
    DEVELOPER = "Axulo Inc"
    
    # Database Configuration
    DATABASE_PATH = "axulo_library.db"
    BACKUP_PATH = "backups/"
    
    # Library Policies
    BORROWING_PERIOD_DAYS = 14
    MAX_BOOKS_PER_MEMBER = 5
    RENEWAL_LIMIT = 2
    
    # Fine System (in currency units)
    DAILY_FINE_RATE = 0.50
    MAX_FINE_AMOUNT = 20.00
    
    # File Paths
    LOG_FILE = "logs/axulo_library.log"
    EXPORT_DIR = "exports/"
    
    # Web Interface (if applicable)
    HOST = "localhost"
    PORT = 5000
    DEBUG = True
    
    # Branding
    BRAND_COLORS = {
        'primary': '#2C5AA0',
        'secondary': '#FF6B35', 
        'accent': '#00A896',
        'dark': '#2A2D34',
        'light': '#F8F9FA'
    }
    
    @classmethod
    def get_borrowing_period(cls):
        """Get borrowing period as timedelta"""
        return timedelta(days=cls.BORROWING_PERIOD_DAYS)
    
    @classmethod
    def create_directories(cls):
        """Create necessary directories"""
        directories = [cls.BACKUP_PATH, cls.EXPORT_DIR, 'logs/']
        for directory in directories:
            os.makedirs(directory, exist_ok=True)
    
    @classmethod
    def get_system_info(cls):
        """Get complete system configuration"""
        return {
            'system_name': cls.SYSTEM_NAME,
            'version': cls.VERSION,
            'developer': cls.DEVELOPER,
            'policies': {
                'borrowing_period_days': cls.BORROWING_PERIOD_DAYS,
                'max_books_per_member': cls.MAX_BOOKS_PER_MEMBER,
                'renewal_limit': cls.RENEWAL_LIMIT,
                'daily_fine_rate': cls.DAILY_FINE_RATE,
                'max_fine_amount': cls.MAX_FINE_AMOUNT
            },
            'paths': {
                'database': cls.DATABASE_PATH,
                'backup': cls.BACKUP_PATH,
                'export': cls.EXPORT_DIR,
                'logs': cls.LOG_FILE
            }
        }
