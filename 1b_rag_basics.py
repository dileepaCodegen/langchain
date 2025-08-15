import os

from langchain_community.vectorstores import chroma

current_dir = os.path.dirname(os.path.abspath(__file__))
persistent_diresctory = os.path.join(current_dir, "db", "chroma_db")

embeddings =

db = chroma(persistent_diresctory=persistent_diresctory, embedding_function=embeddings)

query = "who is Odesseus' wife?"

retriever = db.as_retriever(
    search_type="similarity_score_threshold",
    search_kwargs={"k": 3, "score_threshold": 0.4},
)

relevant_docs = retriever.invoke(query)

print("\n---Relevant Documents ---")
for i, doc in enumerate(relevant_docs, 1):
    print(f"Document {i}:\n{doc.page_content}\n")
    if doc.metadata:
        print(f"Source: {doc.metadata.get('source', 'Unknown')}\n")