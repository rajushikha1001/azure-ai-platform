from azure.ai.formrecognizer import DocumentAnalysisClient
from azure.core.credentials import AzureKeyCredential
from app.core.config import settings

client = DocumentAnalysisClient(
    settings.DOC_ENDPOINT,
    AzureKeyCredential(settings.DOC_KEY)
)

def extract_text(file_bytes):
    poller = client.begin_analyze_document("prebuilt-read", file_bytes)
    result = poller.result()
    return " ".join([line.content for page in result.pages for line in page.lines])
