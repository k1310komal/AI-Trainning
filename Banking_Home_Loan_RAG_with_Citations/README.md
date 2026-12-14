# Banking Home Loan Document Assistant using RAG

## 📌 Project Overview
An AI-powered Banking Document Assistant that uses Retrieval-Augmented Generation (RAG) to answer questions from uploaded Home Loan Guidelines PDF documents with source citations.

## 🎯 Objective
To retrieve relevant information from banking documents and generate accurate, context-based answers using AI.

## 🛠️ Technologies Used
- Python
- Google Colab
- LangChain
- Ollama
- Llama 3.2 (1B)
- Nomic Embeddings
- ChromaDB
- PyPDF

## ✨ Key Features
- Manual PDF Upload
- PDF Text Extraction
- Text Embeddings
- Vector Database Storage
- Semantic Search
- Grounded Prompting
- Source Citations
- Context-Based Answer Generation
- Hallucination Reduction

## 🔄 Workflow
1. Upload Home Loan Guidelines PDF.
2. Extract text from the PDF.
3. Split text into chunks.
4. Generate embeddings using Nomic.
5. Store embeddings in ChromaDB.
6. Retrieve relevant information.
7. Generate answers using Llama 3.2.
8. Display grounded answers with citations.

## 💡 Sample Question
What documents are required for a home loan?

## 📄 Information Retrieved
- Identity Proof
- Address Proof
- Income Proof
- Bank Statements
- Property Documents

## 🔒 Grounded Prompting & Citations
- Uses only uploaded document content.
- Generates answers with source citations.
- Avoids external information.
- Indicates when information is unavailable.

## 🚀 How to Run
1. Clone this repository.
2. Open the notebook in Google Colab.
3. Run the installation cells.
4. Upload your Home Loan Guidelines PDF.
5. Execute the RAG workflow.
6. Ask questions and receive cited answers.

## 🔮 Future Enhancements
- Multiple PDF support.
- Improved retrieval accuracy.
- Interactive chatbot interface.
- Support for multiple banking documents.

## 📌 Project Domain
Artificial Intelligence | Generative AI | Retrieval-Augmented Generation

---
**Note:** Educational project using sample banking guidelines. Not an actual bank policy.
