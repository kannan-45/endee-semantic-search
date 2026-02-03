 Semantic Search Engine:

A high-performance semantic search application built with Endee Vector Database, Streamlit, and Sentence-Transformers. This tool allows users to perform AI-powered searches across local text documents using vector embeddings rather than simple keyword matching.

 Features:
 Semantic Retrieval: Uses `all-MiniLM-L6-v2` to understand the meaning behind queries.
 Vector Storage:Powered by Endee, a lightweight and fast vector database.
 Streamlit UI: A clean, user-friendly interface for document indexing and searching.
 Automated Indexing: Quickly processes all `.txt` files in the `/data` directory.


 Tech Stack:
 Vector DB: Endee (Docker)
 Embeddings: Sentence-Transformers (HuggingFace)
 Frontend: Streamlit
 Language: Python 3.10+

 Setup & Installation:
 1. Run Endee Database (Docker)
Ensure Docker is running and pull the Endee image:
```bash
docker run -p 8081:8081 endeelabs/endee:latest
