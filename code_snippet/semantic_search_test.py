# Standard Library Import
import sys, os
import json
from types import SimpleNamespace


# Third Part Import
from openai import OpenAI
import numpy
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
def get_embedding(text):
    response = client.embeddings.create(
        model=os.getenv("EMBEDDING_MODEL"),
        # input=["I am a good person.", "I am a best person.", "I am a confident person."]
        input=text
    )
    return response.data[0].embedding

def cosine_similarity(A, B):
    dot_prod = numpy.dot(A, B)
    norm_a = numpy.linalg.norm(A)
    norm_b = numpy.linalg.norm(B)
    
    return dot_prod/(norm_a * norm_b)

text1="I am a good person"
text2="I am a best person"
text3="I love programming too much"

embedding1 = get_embedding(text1)
embedding2 = get_embedding(text2)
embedding3 = get_embedding(text3)

similarity12 = cosine_similarity(embedding1, embedding2)
similarity23 = cosine_similarity(embedding2, embedding3)
similarity13 = cosine_similarity(embedding1, embedding3)


print("Similarity between text1 and text2: ", f"{similarity12:2f}")
print("Similarity between text2 and text3: ", f"{similarity23:2f}")
print("Similarity between text1 and text3: ", f"{similarity13:2f}")
