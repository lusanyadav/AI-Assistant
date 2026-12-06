# Standard Library Import
import os
import json

# Third Part Import
from openai import OpenAI
from dotenv import load_dotenv

# Local Module Import
from tools import TOOLS,run_tool
from utilities.utilities import log


load_dotenv()
client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)


stream = client.chat.completions.create(
            model=os.getenv("MODEL"),
            messages=[{"role":"user", "content":"Explain REST API in 100 words"}],
            stream=True
        )
full_response=""
for chunk in stream:
    if not chunk.choices:
        continue
    piece = chunk.choices[0].delta.content
    if piece:
        print(piece, end="", flush=True)
        full_response += piece
        
print(full_response)
