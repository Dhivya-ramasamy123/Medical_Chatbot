import os
from pathlib import Path
# from dotenv import load_dotenv
# load_dotenv()

HF_TOKEN=os.environ.get("HF_TOKEN")
GROQ_API_KEY=os.environ.get("GROQ_API_KEY")
# HUGGINGFACE_REPO_ID="mistralai/Mistral-7B-Instruct-v0.3"
# Get absolute path to project root
PROJECT_ROOT = Path(__file__).parent.parent.parent
DB_FAISS_PATH = str(PROJECT_ROOT / 'vectorstores' / 'db_faiss')
DATA_PATH = str(PROJECT_ROOT / 'data')
CHUNK_SIZE=500
CHUNK_OVERLAP=50
