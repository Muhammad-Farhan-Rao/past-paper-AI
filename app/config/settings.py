import os

from dotenv import load_dotenv

load_dotenv()

TESSERACT_PATH = os.getenv("TESSERACT_PATH")

ENV = os.getenv("ENV")

LOG_LEVEL = os.getenv("LOG_LEVEL")
