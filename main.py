import streamlit as st
import logging
from langchain_helper import get_qa_chain, create_vector_db

# Configure simple logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[logging.StreamHandler()]
)

# Main application code
def main():
    logging.info("Starting ANSWERLY application")
    st.title("ANSWERLY - AI-Powered Q&A System 🤖")
    
    if st.button("Create Knowledgebase"):
        with st.spinner("Creating knowledge base... This may take a moment."):
            create_vector_db()
        st.success("Knowledge base created successfully!")
    
    question = st.text_input("Question:")
    
    if question:
        chain = get_qa_chain()
        response = chain(question)
        st.header("Answer")
        st.write(response["result"])

# Run the main application
if __name__ == "__main__":
    logging.info("Starting application")
    main()
else:
    # Streamlit execution path
    main()