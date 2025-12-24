from dotenv import load_dotenv

load_dotenv()

class Settings:
    APP_NAME: str = "RAG Document Chatbot API"
    VERSION: str = "1.0.0"
    DEBUG: bool = True

settings = Settings()
