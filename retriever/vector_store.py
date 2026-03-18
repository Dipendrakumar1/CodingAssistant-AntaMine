import chromadb
from sentence_transformers import SentenceTransformer

from retriever.project_scanner import scan_project, read_file

# load embedding model
# embedding_model = SentenceTransformer("all-MiniLM-L6-v2")
embedding_model = SentenceTransformer(
    "all-MiniLM-L6-v2",
    local_files_only=True
)

# create chroma client
client = chromadb.Client()

collection = client.create_collection(name="codebase")


def index_project(root_path):
    """
    Convert project files into embeddings
    """

    files = scan_project(root_path)

    for i, file in enumerate(files):

        content = read_file(file)

        if not content:
            continue

        embedding = embedding_model.encode(content).tolist()

        collection.add(
            ids=[str(i)],
            embeddings=[embedding],
            documents=[content],
            metadatas=[{"file_path": file}]
        )


def search_code(query, k=3):
    """
    Find relevant code for a prompt
    """

    query_embedding = embedding_model.encode(query).tolist()

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=k
    )

    return results