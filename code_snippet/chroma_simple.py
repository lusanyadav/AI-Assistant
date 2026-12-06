# Here we uese chromadb to store and search embedding of vector efficiently
import chromadb

chroma = chromadb.Client()

zorvex_collection = chroma.create_collection(
    name="zorvex_collection",
)

zorvex_collection.add(
    ids = ["c0", "c1", "c2", "c3"],
    documents = [
        "Leave Policy - Maternity and Paternity Leave\nMaternity leave is 26 weeks of paid leave. Paternity leave is 10 working days and must be taken within 3 months of the child's birth.",
        "HR - Performance Reviews\nPerformance reviews happen twice a year, in April and October. Ratings are on a scale of 1 to 5, and a rating of 4 or above makes an employee eligible for a bonus.",
        "Travel Expense - Receipts\nClaims without receipts are rejected, except for expenses under 500 rupees, which can be self-declared.",
        "Tech Docs - Deployment Windows\nProduction deployments are allowed on Tuesdays and Thursdays between 11 AM and 4 PM. There are no deployments on Fridays."
    ]
    
    
)

result = zorvex_collection.query(
    query_texts=["What is the maternity leave policy?"],
    n_results=1
)

print(result["documents"][0][0])