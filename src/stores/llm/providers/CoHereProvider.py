from urllib import response

from ...LLMInterface import LLMInterface
from ...LLMEnums import LLMEnums , CohereEnums, DocumentTypeEnums
import cohere
import logging


class CoHereProvider(LLMInterface):
    def __init__(self, api_key: str,  default_input_max_characters: int = 1000, default_output_max_tokens: int = 1000, default_generation_temperature: float = 0.7):
        self.generation_model_id = None
        self.embedding_model_id = None
        self.embedding_size = None
        self.default_input_max_characters = default_input_max_characters
        self.default_output_max_tokens = default_output_max_tokens
        self.default_generation_temperature = default_generation_temperature

        # Get your free API key: https://dashboard.cohere.com/api-keys
        self.api_key = api_key
        self.client = cohere.ClientV2(self.api_key)

        logging.basicConfig(level=logging.INFO)
        self.logger = logging.getLogger(__name__)

    def set_generation_model(self, model_id: str):
        self.generation_model_id = model_id
        self.logger.info(f"Generation model set to {model_id}")

    def set_embedding_model(self, model_id: str, embedding_size: int):
        self.embedding_model_id = model_id
        self.embedding_size = embedding_size
        self.logger.info(f"Embedding model set to {model_id} with size {embedding_size}")


    def process_text(self, text: str) -> str:
        if len(text) > self.default_input_max_characters:
            self.logger.warning(f"Input text exceeds maximum length of {self.default_input_max_characters} characters. Truncating.")
            text = text[:self.default_input_max_characters].strip()
        return text

    def generate_text(self, prompt: str,chat_history: list = [] , max_tokens: int = 100, temperature: float = 0.7) -> str | None:

        if not self.client:
            self.logger.error("Cohere client is not initialized.")
            return None
        
        if not self.generation_model_id:
            raise ValueError("Generation model is not set.")

        max_output_tokens = max_tokens if max_tokens is None else self.default_output_max_tokens
        temperature = temperature if temperature is None else self.default_generation_temperature
        
        chat_history.append(self.construct_prompt(prompt = prompt, role = CohereEnums.USER.value))

        response = self.client.chat(
            model=self.generation_model_id,
            messages=chat_history,
            max_tokens=max_output_tokens,
            temperature=temperature
        )

        text = None
        if response and response.message and response.message.content:
            text = next(
                (item.text for item in response.message.content if item.type == "text"),
                None,
            )

        if not text:
            self.logger.error("Error generating text from Cohere.")
            return None  # or raise an exception, depending on your design choice

        return text

    def embedd_text(self, text: str, document_type: str) -> list[float] | None:

        if not self.client:
            self.logger.error("Cohere client is not initialized.")
            return None
        
        if not self.embedding_model_id:
            self.logger.error("Embedding model is not set.")
            return None  # or raise an exception, depending on your design choice

        input_type = CohereEnums.DOCUMENT.value if document_type == DocumentTypeEnums.DOCUMENT.value else CohereEnums.QUERY.value
        response = self.client.embed(
            model=self.embedding_model_id,
            input_type=input_type,
            texts=[self.process_text(text)],
            embedding_types=["float"]
        
        )
        if not response or not response.embeddings or not response.embeddings.float_:
            self.logger.error("Error generating embeddings from Cohere.")
            return None  # or raise an exception, depending on your design choice

        return response.embeddings.float_[0]


    def construct_prompt(self, prompt: str, role: str | None = None)-> dict:
            return {
                "role": role,
                "content": self.process_text(prompt)
            }