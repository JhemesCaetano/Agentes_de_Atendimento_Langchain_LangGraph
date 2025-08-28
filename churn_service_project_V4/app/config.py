import os
from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "CHANGE_ME")
REDIS_URL = os.getenv("REDIS_URL", "redis://localhost:6379/0")
CUSTOMER_API_URL = os.getenv("CUSTOMER_API_URL", "http://localhost:9001")
OFFERS_API_URL = os.getenv("OFFERS_API_URL", "http://localhost:9000")