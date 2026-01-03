import os
from dotenv import load_dotenv
load_dotenv()

class Settings:
    # Azure OpenAI
    AZURE_OPENAI_ENDPOINT = os.getenv("AZURE_OPENAI_ENDPOINT")
    AZURE_OPENAI_KEY = os.getenv("AZURE_OPENAI_KEY")
    AZURE_OPENAI_DEPLOYMENT = os.getenv("AZURE_OPENAI_DEPLOYMENT")

    # Search
    SEARCH_ENDPOINT = os.getenv("AZURE_SEARCH_ENDPOINT")
    SEARCH_KEY = os.getenv("AZURE_SEARCH_KEY")
    SEARCH_INDEX = os.getenv("AZURE_SEARCH_INDEX")

    # Blob Storage
    STORAGE_CONN = os.getenv("AZURE_STORAGE_CONNECTION_STRING")
    STORAGE_CONTAINER = os.getenv("AZURE_STORAGE_CONTAINER")

    # Document AI
    DOC_ENDPOINT = os.getenv("DOC_ENDPOINT")
    DOC_KEY = os.getenv("DOC_KEY")

    # Speech
    SPEECH_KEY = os.getenv("SPEECH_KEY")
    SPEECH_REGION = os.getenv("SPEECH_REGION")

settings = Settings()
