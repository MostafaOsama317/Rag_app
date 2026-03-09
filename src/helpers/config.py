from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    APP_NAME: str
    APP_VERSION: str
    GENAI_API_KEY: str

    FILE_ALLOWED_TYPES: list[str]
    MAX_FILE_SIZE: int
    FILE_DEFUALT_CHUNK_SIZE : int

    MONGODB_URL : str
    MONGODB_DATABASE : str
    
    class Config:
        env_file = ".env" # كل ال جوا ال env هيتحمل و اقدر استخدمه ك class

def get_settings():
    return Settings()
