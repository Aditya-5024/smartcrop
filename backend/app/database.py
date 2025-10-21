from motor.motor_asyncio import AsyncIOMotorClient
import os
import logging

logger = logging.getLogger(__name__)

class Database:
    def __init__(self):
        self.client = None
        self.database = None
        self._connect()
    
    def _connect(self):
        """Initialize database connection."""
        mongodb_url = os.getenv("MONGODB_URL", "mongodb://localhost:27017")
        database_name = os.getenv("DATABASE_NAME", "smartcrop")
        
        self.client = AsyncIOMotorClient(mongodb_url)
        self.database = self.client[database_name]
        logger.info(f"Database connection initialized for {database_name}")
    
    @property
    def images(self):
        return self.database.images
    
    @property
    def users(self):
        return self.database.users
    
    @property
    def farms(self):
        return self.database.farms

# Global database instance
db = Database()