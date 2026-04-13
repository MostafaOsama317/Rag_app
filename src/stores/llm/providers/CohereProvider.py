from ..LLMInterface import LLMInterface
from ..LLMEnums import CohereEnums , DocumentTypeEnums
import cohere
import logging

class CohereProvider(LLMInterface):
    def __int__(self , api_key : str ,
                defult_input_max_characters : int = 1000,
                defult_generation_output_max_characters : int = 1000,
                defult_generation_temperature : float = 0.1):
        self.api_key = api_key
        self.defult_input_max_characters = defult_input_max_characters
        self.defult_generation_output_max_characters = defult_generation_output_max_characters
        self.defult_generation_temperature = defult_generation_temperature

        self.generation_model_id = None
        self.embedding_model_id = None
        self.embedding_size= None
        
        self.client = cohere.ClientV2(self.api_key)   
        self.logger = logging.getLogger(__name__)

    def set_generation_model_id(self, model_id: str):
        
        self.generation_model_id = model_id
        self.logger.info(f"Generation model ID set to: {model_id}")
   
    def set_embedding_model_id(self, model_id: str, embedding_size: int):
        
        self.embedding_model_id = model_id
        self.embedding_size = embedding_size
        self.logger.info(f"Embedding model ID set to: {model_id} with embedding size: {embedding_size}")
    
    def process_text(self ,text : str):
        return text[:self.defult_input_max_characters].strip()
    
    def generate_text(self , prompt:str , chat_history : list = [] , max_output_token : int = None, temperature : float = 0.1):
        
        if not self.client:
            self.logger.error("Cohere client is not set")
            return None
        
        if self.generation_model_id is None:
            self.logger.error("Generation model ID is not set")
            return None
        
        max_output_token = max_output_token if max_output_token else self.defult_generation_output_max_characters
    
        temperature = temperature if temperature else self.defult_generation_temperature

        response = self.client.chat(
            model = self.generation_model_id,
            chat_history = chat_history,
            messages = self.construct_prompt(prompt=prompt , role=CohereEnums.USER.value),
        ) 
        
        if not response or not response.text:
            self.logger.error("Error while processing text with Cohere API")
            return None
        
        return response.text.strip()
        
    def embed_text(self , text : str , document_type : str = None):
        
        if not self.client:
            self.logger.error("Cohere client is not set")
            return None
        
        if self.embedding_model_id is None:
            self.logger.error("Embedding model ID is not set")
            return None
        
        input_type = CohereEnums.DOCUMENT.value
        
        if document_type == DocumentTypeEnums.QUERY.value:
            input_type = CohereEnums.QUERY.value
        
        response = self.client.embed(
            model=self.embedding_model_id,
            input_type=input_type,
            text=[self.process_text(text)],
            embedding_types=['float']
        )
        if not response or not response.embeddings or not response.embeddings.float:
            self.logger.error("Error while embedding with Cohere")
            return None
        
        return response.embeddings.float[0]
    def construct_prompt(self, prompt: str, role  :str):
        return {
            "role": role,
            "content": self.process_text(prompt)
        }

