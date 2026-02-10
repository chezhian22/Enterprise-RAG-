from langchain.llms import OpenAI
from config import OPENAI_API_KEY
import os

os.environ["OPENAI_API_KEY"] = OPENAI_API_KEY

def load_llm():
    return OpenAI(
        temperature=0,
        max_tokens=300
    )
