from ...LLMInterface import LLMInterface
from ...LLMEnums import LLMEnums
from openai import OpenAI
import logging



class OpenAIProvider(LLMInterface):
    def __init__(self, api_key: str, api_url: str | None = None , default_input_max_characters: int = 1000, default_output_max_tokens: int = 1000, default_generation_temperature: float = 0.7):
        self.generation_model_id = None
        self.embedding_model_id = None
        self.embedding_size = None
        self.default_input_max_characters = default_input_max_characters
        self.default_output_max_tokens = default_output_max_tokens
        self.default_generation_temperature = default_generation_temperature

        self.client = OpenAI(api_key=api_key, base_url=api_url)

        logging.basicConfig(level=logging.INFO)
        self.logger = logging.getLogger(__name__)

    def set_generation_model(self, model_id: str):
        self.generation_model_id = model_id
        self.logger.info(f"Generation model set to {model_id}")
        #return f"Generation model set to {model_id}"

    def set_embedding_model(self, model_id: str, embedding_size: int):
        self.embedding_model_id = model_id
        self.embedding_size = embedding_size
        self.logger.info(f"Embedding model set to {model_id} with size {embedding_size}")
        #return f"Embedding model set to {model_id} with size {embedding_size}"

    def generate_text(self, prompt: str,chat_history: list[dict] = [] , max_tokens: int = 100, temperature: float = 0.7):
        if not self.generation_model_id:
            raise ValueError("Generation model is not set.")

        max_output_tokens = max_tokens if max_tokens is None else self.default_output_max_tokens
        temperature = temperature if temperature is None else self.default_generation_temperature
        
        response = self.client.chat.completions.create(
            model=self.generation_model_id,
            messages=[{"role": "user", "content": prompt}],
            max_tokens=max_output_tokens,
            temperature=temperature
        )
        #return response.choices[0].message['content']

    def embedd_text(self, text: str, document_type: str) -> list[float] | None:
        if not self.client:
            self.logger.error("OpenAI client is not initialized.")
            return None  # or raise an exception, depending on your design choice
            #raise ValueError("OpenAI client is not initialized.")
        
        if not self.embedding_model_id:
            self.logger.error("Embedding model is not set.")
            return None  # or raise an exception, depending on your design choice
            #raise ValueError("Embedding model is not set.")
        
        response = self.client.embeddings.create(
            model=self.embedding_model_id ,
            input=text
        )

        if not response or not response.data :
            self.logger.error("No embedding data returned from OpenAI.")
            return None  # or raise an exception, depending on your design choice
            #raise ValueError("No embedding data returned from OpenAI.")

        return response.data[0].embedding

    def construct_prompt(self, prompt: str, role: dict):
        role_str = f"{role.get('name', 'User')}: {role.get('content', '')}"
        #return f"{role_str}\n{prompt}"