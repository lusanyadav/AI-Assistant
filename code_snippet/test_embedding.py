# Standard Library Import
import sys, os
import json
from types import SimpleNamespace


# Third Part Import
from openai import OpenAI
from dotenv import load_dotenv

# Local Module Import
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from tools import TOOLS,run_tool
from utilities.utilities import log


load_dotenv()
client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)

response = client.embeddings.create(
    model=os.getenv("EMBEDDING_MODEL"),
    input=["I am a good person.", "I am a best person.", "I am a confident person."]
)

print(len(response.data[0].embedding))

for i, emb in enumerate(response.data):
    print(f"Embedding {i+1}, lenght: {len(emb.embedding)}")
    print(emb.embedding[:5])