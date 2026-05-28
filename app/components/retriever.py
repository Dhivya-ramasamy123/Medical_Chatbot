from langchain_core.prompts import PromptTemplate
from langchain_classic.chains import RetrievalQA
from app.components.llm import load_llm
from app.components.vector_store import load_vector_store
from app.common.logger import get_logger
from app.common.custom_exception import CustomException
from app.Config.config import HF_TOKEN,HUGGINGFACE_REPO_ID

logger=get_logger(__name__)

CUSTOM_PROMPT_TEMPLATE = """ "You are an Medical assistant for question-answering tasks. "
    "Use the following pieces of retrieved context to answer "
    "the question. If you don't know the answer, say that you "
    "don't know. Use three sentences maximum and keep the "
    "answer concise."
    "\n\n"
    "{context}" in the context.
"""
def set_custom_prompt():
    return PromptTemplate(
        template=CUSTOM_PROMPT_TEMPLATE,
        input_variables=["context","question"]
    )

def create_qa_chain():
    try:
        logger.info("Loading the vectorstore")
        db=load_vector_store()

        if db is None:
            raise CustomException("vector store is not present")
        llm=load_llm()
        if llm is None:
            raise CustomException("LLM is not loaded")
        

        qa_chain=RetrievalQA.from_chain_type(
            llm=llm,
            chain_type="stuff",
            retriever=db.as_retriever(search_kwargs={'k':1}),
            return_source_documents=False,
            chain_type_kwargs={"prompt":set_custom_prompt()}
        )

        logger.info("Successfully created QA chain")

        return qa_chain
    except Exception as e:
        error_message=CustomException("Failed to generate QA chain",e)
        logger.error(str(error_message))
        raise error_message
 