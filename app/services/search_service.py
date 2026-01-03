from azure.search.documents import SearchClient
from azure.search.documents.models import Vector
from azure.core.credentials import AzureKeyCredential
from app.core.config import settings

client = SearchClient(
    endpoint=settings.SEARCH_ENDPOINT,
    index_name=settings.SEARCH_INDEX,
    credential=AzureKeyCredential(settings.SEARCH_KEY)
)

def insert_doc(content, embedding):
    client.upload_documents([{
        "content": content,
        "vector": embedding
    }])


def search_vector(query_vec):
    results = client.search(
        search_text=None,
        vectors=[Vector(value=query_vec, k=3, fields="vector")]
    )
    return [r["content"] for r in results]
