
import faiss
import numpy as np
import ollama
from langchain_text_splitters import RecursiveCharacterTextSplitter

# Read document
with open("data.txt", "r", encoding="utf-8") as f:
    text = f.read()

# Split text
splitter = RecursiveCharacterTextSplitter(
    chunk_size=100,
    chunk_overlap=20
)
chunks = splitter.split_text(text)

# Create embeddings
embeddings = []

for chunk in chunks:
    embedding = ollama.embed(
        model="snowflake-arctic-embed",
        input=chunk
    )["embeddings"][0]

    embeddings.append(embedding)

# Convert to NumPy array
embedding_matrix = np.array(embeddings, dtype="float32")

# Print only total embedding values
print("Snowflake Total Embedding Values:", embedding_matrix.size)

# Create FAISS index
dimension = embedding_matrix.shape[1]
index = faiss.IndexFlatL2(dimension)
index.add(embedding_matrix)

print("Documents indexed successfully!")

# Save index
faiss.write_index(index, "snowflake_index.bin")

# Ask question
question = input("Ask a question: ")

# Embed question
query_embedding = ollama.embed(
    model="snowflake-arctic-embed",
    input=question
)["embeddings"][0]

query_vector = np.array([query_embedding], dtype="float32")

# Search similar chunks
distances, indices = index.search(
    query_vector, k=min(2, len(chunks))
)

# Retrieve context
context = "\n".join(
    [chunks[i] for i in indices[0] if i != -1]
)

# Create prompt
prompt = f"""
Answer using the context below.

Context:
{context}

Question:
{question}
"""

# Generate answer
response = ollama.chat(
    model="llama3.2:latest",
    messages=[
        {"role": "user", "content": prompt}
    ]
)

print("\nAnswer:\n")
print(response["message"]["content"])
