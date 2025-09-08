from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_google_genai import GoogleGenerativeAI
from langchain_community.document_loaders import CSVLoader
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough
import os
from dotenv import load_dotenv

load_dotenv()

llm = GoogleGenerativeAI(
    model="gemini-2.0-flash-lite",
    google_api_key=os.environ["GOOGLE_API_KEY"],
    temperature=0.1
)

instructor_embeddings = HuggingFaceEmbeddings(
    model_name="hkunlp/instructor-large",
    model_kwargs={'device': 'cpu'},
    encode_kwargs={'normalize_embeddings': True}
)

vectordb_file_path = "faiss_index"

def create_vector_db():
    loader = CSVLoader(file_path='company_faqs.csv', source_column="prompt")
    data = loader.load()

    vectordb = FAISS.from_documents(
        documents=data,
        embedding=instructor_embeddings
    )
    vectordb.save_local(vectordb_file_path)

def get_qa_chain():
    vectordb = FAISS.load_local(
        vectordb_file_path,
        instructor_embeddings,
        allow_dangerous_deserialization=True
    )
    retriever = vectordb.as_retriever(score_threshold=0.7)

    prompt_template = """Given the following context and a question, generate an answer based on this context only.


CONTEXT: {context}

QUESTION: {question}"""

    prompt = PromptTemplate(
        template=prompt_template,
        input_variables=["context", "question"]
    )
    
    # Define the LCEL chain
    chain = (
        {"context": retriever, "question": RunnablePassthrough()}
        | prompt
        | llm
        | StrOutputParser()
    )
    
    # Wrap the chain to maintain compatibility with the existing interface
    def qa_chain_wrapper(query):
        result = chain.invoke(query)
        return {"result": result}
    
    return qa_chain_wrapper

if __name__ == "__main__":
    create_vector_db()
    chain = get_qa_chain()
    result = chain("Do you have a JavaScript course?")
    print(result["result"])
