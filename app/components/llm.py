# from langchain_community.llms import HuggingFaceEndpoint
# from langchain_huggingface import HuggingFaceEndpoint
from langchain_groq import ChatGroq
from app.Config.config import GROQ_API_KEY
from app.common.logger import get_logger
from app.common.custom_exception import CustomException

logger=get_logger(__name__)

def load_llm(model_name: str="llama-3.1-8b-instant", groq_api_key: str=GROQ_API_KEY):
    try:
        logger.info("loading groq llm")

        llm=ChatGroq(
            groq_api_key=groq_api_key,
            model_name=model_name,
            temperature=0.3,
            max_tokens=256
        )

        logger.info("LLM loaded successfully")
        return llm

    except Exception as e:
        error_message=CustomException("Failed to load llm",e)
        logger.error(str(error_message))
        return None
           

        


   