from .LLMEnums import LLMEnums
from .providers import OpenAIProvider , CohereProvider

class LLMProviderFactory:
    def __init__(self , config : dict):
        self.config = config
    
    def create(self , provider_name : str):
        if provider_name == LLMEnums.OPENAI.value:
            return OpenAIProvider(
                api_key = self.config.OPENAI_API_KEY,
                api_url = self.config.OPENAI_API_URL,
                defult_input_max_characters = self.config.INPUT_DEFUALT_MAX_CHARACTERS,
                defult_generation_output_max_characters = self.config.GENERATION_OUTPUT_DEFUALT_MAX,
                defult_generation_temperature = self.config.GENERATION_DEFUALT_TEMPERATURE
            )

        if provider_name == LLMEnums.COHERE.value:
            return CohereProvider(
                api_key = self.config.COHERE_API_KEY,
                defult_input_max_characters = self.config.INPUT_DEFUALT_MAX_CHARACTERS,
                defult_generation_output_max_characters = self.config.GENERATION_OUTPUT_DEFUALT_MAX,
                defult_generation_temperature = self.config.GENERATION_DEFUALT_TEMPERATURE
            )

        return None