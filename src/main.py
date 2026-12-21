from fastapi import  FastAPI
from routes import base , data
from motor.motor_asyncio import AsyncIOMotorClient
from helpers.config import get_settings
from contextlib import asynccontextmanager

from models.ProjectModel import ProjectModel
from .stores.LLMProviderFactory import LLMProviderFactory


@asynccontextmanager
async def startup_db_client(app: FastAPI):
    settings = get_settings()
    mongodb_client = AsyncIOMotorClient(settings.MONGODB_URI)
    app.state.mongodb_client = mongodb_client
    app.state.mongodb = mongodb_client[settings.MONGODB_DATABASE]


    llm_provider_factory = LLMProviderFactory(settings.dict())

    if not settings.EMBEDDING_MODEL_ID:
        raise ValueError("EMBEDDING_MODEL_ID must be set")
    if not settings.GENERATION_MODEL_ID:
        raise ValueError("GENERATION_MODEL_ID must be set")

    if not settings.EMBEDDING_MODEL_SIZE:
        raise ValueError("EMBEDDING_MODEL_SIZE must be set")

    # Initialize LLM providers based on the configuration
    app.state.generation_client = llm_provider_factory.create(settings.GENERATION_BACKEND)
    app.state.generation_client.set_generation_model(settings.GENERATION_MODEL_ID)

    app.state.embedding_client = llm_provider_factory.create(settings.EMBEDDING_BACKEND)
    app.state.embedding_client.set_embedding_model(settings.EMBEDDING_MODEL_ID, settings.EMBEDDING_MODEL_SIZE)

    try:
        # Initialize indexes once during startup
        project_model = ProjectModel(app.state.mongodb)
        await project_model.init_collection()

        yield  # app runs and processes requests here
    finally:
        # Close the Motor client connection pool safely
        mongodb_client.close()


app = FastAPI(lifespan=startup_db_client)
app.include_router(base.base_router)
app.include_router(data.data_router)
