import os
from langchain_community.document_loaders import DirectoryLoader,PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from app.common.custom_exception import CustomException
from app.common.logger import get_logger
from app.Config.config import DATA_PATH,CHUNK_SIZE,CHUNK_OVERLAP 

logger=get_logger(__name__)

def load_pdf_files():
    try:
        if not os.path.exists(DATA_PATH):
            raise(CustomException("Data path does not exist"))
        logger.info(f"Loading files from {DATA_PATH}")

        loader=DirectoryLoader(DATA_PATH,glob="*.pdf",loader_cls=PyPDFLoader)
        documents=loader.load()

        if not documents:
            logger.warning('No pdfs were found')
        else:
            logger.info(f"succefully loaded {len(documents)} documents")
        return documents

    except Exception as e:
        error_message=CustomException("Failed to load pdf",e)
        logger.error(str(error_message))


def create_text_chunks(documents):
    try:
        if not documents:
            raise CustomException("No documents were found")
        
        logger.info(f"Splitting {len(documents)} into chunks")
        text_splitter=RecursiveCharacterTextSplitter(chunk_size=CHUNK_SIZE,chunk_overlap=CHUNK_OVERLAP)
        text_chunks=text_splitter.split_documents(documents)
        logger.info(f"generated  {len(text_chunks)} chunks")
        return text_chunks
    
    except Exception as e:
        error_message=CustomException("Failed to generate chunks")
        logger.error(str(error_message))
