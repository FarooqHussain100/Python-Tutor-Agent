from agents import AsyncOpenAI, OpenAIChatCompletionsModel, RunConfig
from dotenv import load_dotenv
import os

load_dotenv()

openai_key = os.getenv("OPENAI_API_KEY")

openai_client = AsyncOpenAI(
    api_key=openai_key
)

model = OpenAIChatCompletionsModel(
    model="gpt-4o-mini",
    openai_client=openai_client
)

config= RunConfig(
    model=model,
    model_provider=openai_client,
)