# Standard Library Import
import os
import json
from types import SimpleNamespace


# Third Part Import
from openai import OpenAI
import numpy
from dotenv import load_dotenv

load_dotenv()
client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)

EMBEDDING_MODEL=os.getenv("EMBEDDING_MODEL")
KB_FOLDER=os.getenv("KB_FOLDER")


# Get the embedding of a text from embedding model
def get_embedding(text):
    response = client.embeddings.create(
        model=os.getenv("EMBEDDING_MODEL"),
        # input=["I am a good person.", "I am a best person.", "I am a confident person."]
        input=text
    )
    return response.data[0].embedding

# Get the cosine similarity between the two vectors
def cosine_similarity(A, B):
    dot_prod = numpy.dot(A, B)
    norm_a = numpy.linalg.norm(A)
    norm_b = numpy.linalg.norm(B)
    
    return dot_prod/(norm_a * norm_b)


# Load the document
def load_document(folder=KB_FOLDER):
    documents=[]
    for filename in sorted(os.listdir(folder)):
        if not filename.endswith(".txt"):
            continue
        
        path = os.path.join(folder, filename)
        with open(path, "r", encoding="utf-8") as f:
            documents.append(
                {
                "source":filename,
                "text":f.read()
                }
            )
    return documents


# Add embedding in the documets
def add_ambeddings(documents):
    for document in documents:
        vector_embedding = get_embedding(document["text"])
        document["vector"]=vector_embedding
        
    return documents


# Search method to search the top k documents for user query
def search(query, documents, top_k=3):
    query_vector= get_embedding(query)
    results=[]
    for document in documents:
        score = cosine_similarity(query_vector, document["vector"])
        results.append(
            {
                "score":score,
                "scource":document["source"],
                "text":document["text"],
                "size":len(document["text"])
                
            }
        )
    
    results.sort(key=lambda rec:rec["score"], reverse=True)
    
    return results[:top_k]

# Testing method

def test(user_query, documents, top_k=3):
    print(f"\nUser Query: {user_query} \n")
    
    results = search(user_query, documents, top_k)
    
    for r in results:
        print(f" {r["score"]:.2f} - {r["scource"]} - {r["size"]} characters")
        

# Let's start the testing

documents = load_document()
documents = add_ambeddings(documents)

print(f"We have embedded {len(documents)} documents.")
user_query="How many leave I will get for maternity leaves?"
# results = search(user_query, documents, 3)
test(user_query, documents, 3)

    