
import os
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

class ConfigReader:

    @staticmethod
    def get_config(key):
        return os.getenv(key)
