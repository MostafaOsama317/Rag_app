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
    
    GENERATION_BACKEND : str
    EMBEDDING_BACKEND : str

    OPENAI_API_KEY : str = None
    OPENAI_API_URL : str = None
    COHERE_API_KEY : str = None

    GENERATION_MODEL_ID : str = None
    EMBEDDING_MODEL_ID : str = None
    EMBEDDING_MODEL_SIZE : int = None
    INPUT_DEFUALT_MAX_CHARACTERS : int = None
    GENERATION_OUTPUT_DEFUALT_MAX_CHARACTERS : int = None
    GENERATION_DEFUALT_TEMPERATURE : float = None

    VECTOR_DB_BACKEND : str
    VECTOR_DB_PATH : str
    VECTOR_DB_DISTANCE_METODE : str = None
    
    class Config:
        env_file = ".env" # كل ال جوا ال env هيتحمل و اقدر استخدمه ك class

def get_settings():
    return Settings()
