import os

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

load_dotenv(os.environ.get("TASK6_ENV_FILE", "/home/olan/projects/research_deepagent/.env"))

model = ChatOpenAI(
    model=os.environ["AGENTSEEK_MODEL"],
    api_key=os.environ["OPENAI_API_KEY"],
    base_url=os.environ["OPENAI_API_BASE"],
    temperature=0,
)
