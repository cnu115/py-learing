import os
from dotenv import load_dotenv

load_dotenv()

MONGODB_URL = os.getenv("MONGODB_URL", "mongodb://localhost:27017")
DATABASE_NAME = os.getenv("DATABASE_NAME", "ai_crud_db")
COLLECTION_NAME = os.getenv("COLLECTION_NAME", "items")
AI_MODEL_NAME = os.getenv("AI_MODEL_NAME", "distilbert-base-uncased-finetuned-sst-2-english")
