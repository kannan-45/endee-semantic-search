
 Semantic Search Engine:

Project Overview & Problem Statement:

Traditional search systems rely on Keyword Matching, which often fails when a user searches for a concept rather than a specific word (e.g., searching for "monuments" won't find a document about the "Eiffel Tower" unless that specific word is present).

EndeeDoc Insight solves this by implementing Semantic Search. It understands the context and intent behind a query, allowing for high-accuracy document retrieval across a local knowledge base.

---

System Design & Technical Approach:

The application follows the RAG (Retrieval-Augmented Generation) architecture pattern:

1. Document Ingestion: A pipeline reads raw text files from a local directory.
2. Embedding Generation: We use the `all-MiniLM-L6-v2` transformer model to convert text strings into 384-dimensional dense vectors (mathematical representations of meaning).
3. Vector Indexing: These vectors are stored in a specialized database that supports high-speed similarity searches.
4. Query & Retrieval: User queries are vectorized in real-time and compared against the stored documents using Cosine Similarity.

---

Endee Implementation:

Endee serves as the core Vector Database for this project. Unlike a standard SQL database, Endee is optimized for high-dimensional data.

Collection Management:The app dynamically creates and manages an Endee collection with a 384-dimension configuration to match our embedding model.
Vector Storage:Each document is stored as a unique ID with its corresponding vector and "payload" (the original text).
Semantic Querying: When a search is performed, we hit the Endee endpoint to retrieve the top  nearest neighbors based on vector distance, ensuring the most relevant results appear first.

---

Setup & Execution Instructions:

1. Prerequisites:
  Python 3.10+
  Docker (required for the Endee engine)

2. Start the Vector Database

Pull and run the Endee image via Docker:

```bash
docker run -p 8081:8081 endeelabs/endee:latest

```

3. Install Dependencies

Navigate to the project folder and install the required Python libraries:

```bash
pip install -r requirements.txt

```

4. Run the Application

Launch the Streamlit interface:

```bash
streamlit run app.py
