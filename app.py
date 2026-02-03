import streamlit as st
from endee import Client
from sentence_transformers import SentenceTransformer
import os

# 1. Setup
st.set_page_config(page_title="Endee Semantic Search", layout="wide")
st.title(" EndeeDoc Insight")

@st.cache_resource
def load_models():
    # Standard connection to Endee Docker
    client = Client(host="http://localhost", port=8081)
    encoder = SentenceTransformer('all-MiniLM-L6-v2')
    return client, encoder

try:
    client, encoder = load_models()
except Exception as e:
    st.error(f"Connection Error: {e}")
    st.stop()

# 2. Sidebar - Document Indexing
with st.sidebar:
    st.header("Database Management")
    if st.button("Index Documents"):
        # Create collection and index files from /data folder
        client.create_collection(name="docs", dimension=384)
        if os.path.exists("data"):
            for file_name in os.listdir("data"):
                if file_name.endswith(".txt"):
                    with open(os.path.join("data", file_name), "r") as f:
                        text = f.read()
                        vector = encoder.encode(text).tolist()
                        client.collection("docs").insert(
                            id=file_name, vector=vector, payload={"content": text}
                        )
            st.success("Documents Indexed Successfully!")

# 3. Search UI
query = st.text_input("Search your documents:")
if query:
    query_vector = encoder.encode(query).tolist()
    results = client.collection("docs").search(vector=query_vector, limit=3)
    
    for res in results:
        with st.expander(f"Result: {res.id}"):
            st.write(res.payload['content'])