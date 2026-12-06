# In this code we use our embedding model to find the embedding of vector and store it in chromadb.
# Then chromadb use the effeciant serch for the user query - note we do not pass the user query instead we pass the user query's embedding.

import os
import chromadb
from openai import OpenAI
from dotenv import load_dotenv
load_dotenv()

client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)
EMBEDDED_MODEL = os.getenv("EMBEDDING_MODEL")

# Get the embedding of any text using the OpenAI API
def get_embedding(text):
    response = client.embeddings.create(
        model=EMBEDDED_MODEL,
        input=text
    )
    return response.data[0].embedding


chunks = {
    "c0":"Leave Policy - Maternity and Paternity Leave\nMaternity leave is 26 weeks of paid leave. Paternity leave is 10 working days and must be taken within 3 months of the child's birth.",
    "c1": "HR - Performance Reviews\nPerformance reviews happen twice a year, in April and October. Ratings are on a scale of 1 to 5, and a rating of 4 or above makes an employee eligible for a bonus.",
    "c2":"Travel Expense - Receipts\nClaims without receipts are rejected, except for expenses under 500 rupees, which can be self-declared.",
    "c3":"Tech Docs - Deployment Windows\nProduction deployments are allowed on Tuesdays and Thursdays between 11 AM and 4 PM. There are no deployments on Fridays."
}

ids = list(chunks.keys())
documents = list(chunks.values())
embeddings=[]

for docs in documents:
    embedding = get_embedding(docs)
    embeddings.append(embedding)

chroma = chromadb.PersistentClient(path="./chromadbStorage")

zorvex_collection = chroma.get_or_create_collection(
    name="zorvex_collection",
    configuration={
        "hnsw":{
            "space":"cosine"
        }
    }
)

# upsert - if id is present then update the document and embedding else insert the new document and embedding.
zorvex_collection.upsert(
    ids = ids,
    documents = documents,
    embeddings=embeddings
    
)

query_text = "What is the maternity leave policy?"
query_embedding = get_embedding(query_text)

result = zorvex_collection.query(
    query_embeddings=[query_embedding],
    n_results=1
)

print(result["documents"][0][0])