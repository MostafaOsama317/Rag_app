import logging
from ..LLMInterface import LLMInterface
from ..LLMEnums import OpenAIEnums
from openai import OpenAI

class OpenAIProvider(LLMInterface): 

    def __init__(self , api_key : str , api_url : str = None,
                 defult_input_max_characters : int = 1000,
                 defult_generation_output_max_characters : int = 1000,
                 defult_generation_temperature : float = 0.1):
        self.api_key = api_key
        self.api_url = api_url
        self.defult_input_max_characters = defult_input_max_characters
        self.defult_generation_output_max_characters = defult_generation_output_max_characters
        self.defult_generation_temperature = defult_generation_temperature
        self.generation_model_id = None
        self.embedding_model_id = None
        self.embedding_size= None

        self.client =OpenAI(api_key=self.api_key, api_url=self.api_url)
        self.logger = logging.getLogger(__name__)

    # if there is a variable will changed in run time do a function for it to update the variable
    def set_generation_model_id(self, model_id: str):
        self.generation_model_id = model_id
        self.logger.info(f"Generation model ID set to: {model_id}")

    def set_embedding_model_id(self, model_id: str, embedding_size: int):
        self.embedding_model_id = model_id
        self.embedding_size = embedding_size
        self.logger.info(f"Embedding model ID set to: {model_id} with embedding size: {embedding_size}")
    
    def process_text(self ,text : str):
        return text[:self.defult_input_max_characters].strip()

    def generate_text(self , prompt:str , chat_history : list = [] ,        max_output_token : int = None,
                      temperature : float = None):
        if not self.client:
            self.logger.error("openai client is not set")
            return None
        if not self.generation_model_id:
            self.logger.error("Generation model ID is not set")
            return None
        
        max_output_token = max_output_token if max_output_token else self.defult_generation_output_max_characters
        
        temperature = temperature if temperature else self.defult_generation_temperature
    
        chat_history.append(
            self.construct_prompt(prompt=prompt , role=OpenAIEnums.USER.value)
        )
        response = self.client.chat.completions.create(
            model=self.generation_model_id,
            messages=chat_history,
            max_tokens=max_output_token,
            temperature=temperature
        )

        if not response or not response.choices or len(response.choices) == 0 or not response.choices[0].message:
            self.logger.error("Error while get gerneration from OpenAI")
            return None
        
        return response.choices[0].message['content'] # --> return generated text


    def embed_text(self , text : str , document_type : str = None):
        if not self.client:
            self.logger.error("openai client is not set")
            return None
        if not self.embedding_model_id:
            self.logger.error("Embedding model ID is not set")
            return None
        
        response = self.client.embeddings.create(
            model=self.embedding_model_id,
            input=text,
            )
    
        if not response or not response.data or len(response.data) == 0 or not response.data[0].embedding:
            self.logger.error("Failed to get embedding from OpenAI response")
            return None
        
        return response.data[0].embedding # --> return Embeddings  
            
    def construct_prompt(self , prompt : str , role : str): # --> this function to construct the prompt in the right format for the model to understand it [{"role": "system", "content": "You are a helpful assistant."}, {"role": "user", "content": "What is the capital of France?"}]
        return {
            "role": role,
            "content": self.process_text(prompt)
        }
            