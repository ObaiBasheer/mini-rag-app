from .LLMEnums import LLMEnums , OpenAIEnums
from .llm.providers import OpenAIProvider , CoHereProvider

class LLMProviderFactory:
    def __init__(self,config:dict):
        self.config = config

    def create(self, provider_type: str ) -> OpenAIProvider | CoHereProvider:
        if provider_type == LLMEnums.OPENAI.value:
            return OpenAIProvider(
                api_key=self.config.get("OPENAI_API_KEY"), # type: ignore
                api_url=self.config.get("OPENAI_API_URL"),
                default_input_max_characters=self.config.get("DEFAULT_INPUT_MAX_CHARACTERS", 1000),
                default_output_max_tokens=self.config.get("DEFAULT_OUTPUT_MAX_TOKENS", 1000),
                default_generation_temperature=self.config.get("DEFAULT_GENERATION_TEMPERATURE", 0.7)
            )
        elif provider_type == LLMEnums.COHERE.value:
            return CoHereProvider(
                api_key=self.config.get("COHERE_API_KEY"), # type: ignore
                default_input_max_characters=self.config.get("DEFAULT_INPUT_MAX_CHARACTERS", 1000),
                default_output_max_tokens=self.config.get("DEFAULT_OUTPUT_MAX_TOKENS", 1000),
                default_generation_temperature=self.config.get("DEFAULT_GENERATION_TEMPERATURE", 0.7)
            )
        else:
            raise ValueError(f"Unsupported provider type: {provider_type}")



