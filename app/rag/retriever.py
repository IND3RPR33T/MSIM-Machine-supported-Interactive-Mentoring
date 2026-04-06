import os
from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings


class RAGRetriever:
    def __init__(self, vectorstore_path):
        self.vectorstore_path = vectorstore_path
        self.embeddings = OpenAIEmbeddings()
        self.vectorstore = None

        # Only load if the index already exists (documents have been ingested)
        index_file = os.path.join(vectorstore_path, "index.faiss")
        if os.path.exists(index_file):
            self.vectorstore = FAISS.load_local(
                vectorstore_path,
                self.embeddings,
                allow_dangerous_deserialization=True
            )

    async def retrieve(self, query: str) -> str:
        if self.vectorstore is None:
            return "No documents have been ingested yet. Please upload PDFs using the /rag/ingest endpoint."
        
        docs = self.vectorstore.similarity_search(query, k=5)
        context = "\n".join([doc.page_content for doc in docs])
        return context
