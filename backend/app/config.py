from pydantic_settings import BaseSettings
from typing import Optional
import os


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""
    
    # App Configuration
    app_name: str = "SmartCrop API"
    app_version: str = "1.0.0"
    debug: bool = False
    
    # Server Configuration
    host: str = "0.0.0.0"
    port: int = 8000
    workers: int = 1
    
    # Database Configuration
    mongodb_url: str = "mongodb://localhost:27017"
    database_name: str = "smartcrop"
    
    # File Upload Configuration
    upload_dir: str = "tmp/smartcrop_images"
    max_file_size: int = 10 * 1024 * 1024  # 10MB
    allowed_extensions: set = {'.jpg', '.jpeg', '.png', '.tiff', '.bmp', '.webp'}
    
    # Security
    secret_key: str = "your-secret-key-change-this"
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 30
    
    # CORS Configuration
    cors_origins: list = ["http://localhost:3000", "http://127.0.0.1:3000"]
    
    # Logging Configuration
    log_level: str = "INFO"
    log_format: str = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    
    # Processing Configuration
    processing_queue_size: int = 100
    max_processing_attempts: int = 3
    
    class Config:
        env_file = ".env"
        case_sensitive = False
        
        @classmethod
        def parse_env_var(cls, field_name: str, raw_val: str):
            """Parse environment variables with special handling for lists and sets."""
            if field_name == 'cors_origins':
                return [x.strip() for x in raw_val.split(',')]
            elif field_name == 'allowed_extensions':
                return set(x.strip() for x in raw_val.split(','))
            return cls.json_loads(raw_val)


# Global settings instance
settings = Settings()

# Ensure upload directory exists
os.makedirs(settings.upload_dir, exist_ok=True)