import os
from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY=os.getenv("OPENAI_API_KEY","")
IMAGEKIT_PRIVATE_KEY=os.getenv("IMAGEKIT_PRIVATE_KEY","")
IMAGEKIT_PUBLIC_KEY=os.getenv("IMAGEKIT_PUBLIC_KEY","")
IMAGE_URL_ENDPOINT=os.getenv("IMAGE_URL_ENDPOINT","")


DATABASE_URL="sqlite:///./Imageengine.db"