# ANSWERLY - AI-Powered Q&A System for E-Learning Platforms 🤖

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue)](https://www.python.org/downloads/)
[![LangChain](https://img.shields.io/badge/LangChain-Latest-green)](https://python.langchain.com/)
[![Streamlit](https://img.shields.io/badge/Streamlit-Latest-red)](https://streamlit.io/)
[![Google Gemini](https://img.shields.io/badge/Google%20Gemini-API-orange)](https://ai.google.dev/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

## 🎯 Overview

**ANSWERLY** is an intelligent, end-to-end LLM-based Question & Answer system specifically designed to revolutionize customer support for e-learning platforms. Built using the powerful LangChain framework and state-of-the-art AI technologies, it automatically handles repetitive customer queries, reducing manual workload and providing instant, accurate responses 24/7.

## 🚀 Problem Statement

Many e-learning platforms face significant challenges with repetitive user queries in their help centers, requiring manual responses from support teams. This creates several critical issues:

- **Manual Response Burden**: Support teams spend countless hours answering the same questions repeatedly
- **Delayed Response Times**: Students and users wait for human agents to respond, impacting learning experience
- **Scalability Issues**: Growing user base overwhelms support capacity, leading to longer wait times
- **Inconsistent Answers**: Different support agents may provide varying responses to similar queries
- **Resource Inefficiency**: Valuable human resources are tied up in repetitive tasks instead of complex problem-solving
- **24/7 Availability Gap**: Limited support hours leave users without assistance during off-hours

## 💡 Solution Overview

ANSWERLY is an innovative solution that leverages advanced Natural Language Processing and Retrieval-Augmented Generation (RAG) technology to address these challenges comprehensively:

### Core Capabilities
- ✅ **Instant Automated Responses**: Provides immediate answers to frequently asked questions
- ✅ **Seamless Integration**: Easy integration with existing e-learning platforms and websites
- ✅ **Reduced Workload**: Significantly decreases manual support team workload
- ✅ **Improved User Experience**: Quick query resolution enhances student satisfaction
- ✅ **Consistent Accuracy**: Maintains uniform, reliable responses across all interactions
- ✅ **Scalable Architecture**: Effortlessly handles growing user demands without performance degradation
- ✅ **Continuous Learning**: Adapts and improves from new questions and feedback
## 📁 Project Structure

```
Answerly-QA-System/
├── 📄 main.py                 # Streamlit web interface
├── 🔧 langchain_helper.py     # Core LangChain logic
├── 📊 company_faqs.csv        # Knowledge base data
├── 🔐 .env                    # Environment variables
├── 📋 requirements.txt        # Python dependencies
├── 📚 README.md              # Project documentation
├── 🧪 Research_Testing.ipynb # Development notebook
├── 📁 faiss_index/           # Vector database storage
│   ├── index.faiss
│   └── index.pkl
└── 🚫 .gitignore             # Git ignore rules
```

## 🌟 Key Features

### Natural Language Understanding
- 🧠 **Advanced NLP**: Sophisticated understanding of user queries in natural language
- 🎯 **Context-Aware Responses**: Intelligent responses tailored specifically to the e-learning domain
- 🔍 **Semantic Search**: Advanced vector similarity matching for precise answer retrieval
- 💬 **Human-like Interaction**: Natural conversation flow that feels intuitive to users

### Intelligent Learning & Adaptation
- 📚 **Continuous Learning**: System learns and improves from new questions and interactions
- 🔄 **Knowledge Base Evolution**: Automatically incorporates new information and updates
- 📊 **Performance Optimization**: Self-improving accuracy through usage patterns analysis
- 🎓 **Domain Specialization**: Specifically trained for e-learning contexts and terminology

### Integration & Deployment
- ⚡ **Easy Deployment**: Simple setup process with minimal technical requirements
- 🔗 **Seamless Integration**: Smooth integration with existing e-learning platforms and websites
- 📱 **Multi-Platform Support**: Works across desktop, mobile, and tablet devices
- 🌐 **API-Ready**: RESTful API for custom integrations and third-party applications

### Technical Excellence
- 🚀 **Real-time Processing**: Instant query processing and response generation
- 🛡️ **Robust Error Handling**: Graceful handling of unknown queries and edge cases
- 📈 **Scalable Architecture**: Handles growing knowledge bases and user loads efficiently
- 🔧 **Highly Configurable**: Adjustable parameters for fine-tuning performance and behavior

## 🛠️ Technical Implementation

## 🛠️ Technology Stack

- **🧠 LLM**: Google Gemini Pro (Latest AI model)
- **🔗 Framework**: LangChain (RAG implementation)
- **🎨 Frontend**: Streamlit (Interactive web interface)
- **🔍 Vector Store**: FAISS (Efficient similarity search)
- **📊 Embeddings**: HuggingFace InstructorEmbeddings
- **💾 Data Source**: CSV-based knowledge base
- **🐍 Language**: Python 3.8+


### Key Technical Components
- **Embedding Models**: HuggingFace InstructorEmbeddings for semantic understanding
- **Vector Storage**: FAISS for efficient similarity search and retrieval
- **Document Processing**: CSV-based knowledge base management with automatic vectorization
- **Response Generation**: Context-aware answer generation using retrieved knowledge
- **Web Interface**: Responsive Streamlit application for user interactions

## 🚀 Usage Instructions

### Prerequisites

- Python 3.8 or higher
- Google AI API key ([Get it here](https://ai.google.dev/))
- Git (for cloning the repository)

### Step-by-Step Setup

1. **Clone the Repository**
   ```bash
   git clone https://github.com/yourusername/Answerly-QA-System.git
   cd Answerly-QA-System
   ```

2. **Create Virtual Environment**
   ```bash
   # Create virtual environment
   python -m venv venv
   
   # Activate virtual environment
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure Environment Variables**
   ```bash
   # Create .env file with your Google API key
   echo "GOOGLE_API_KEY='your_google_api_key_here'" > .env
   ```

5. **Prepare Knowledge Base**
   - Update `company_faqs.csv` with your Q&A data
   - Format: Two columns - `prompt` (questions) and `response` (answers)
   - Example:
     ```csv
     prompt,response
     "What are your course timings?","Our courses are available 24/7 with flexible scheduling."
     "Do you provide certificates?","Yes, we provide industry-recognized certificates upon completion."
     ```

6. **Launch the Application**
   ```bash
   streamlit run main.py
   ```

7. **Initialize Knowledge Base**
   - Open the web interface (typically at `http://localhost:8501`)
   - Click "Create Knowledgebase" to process your FAQ data
   - Wait for the vectorization process to complete

8. **Start Using ANSWERLY**
   - Enter questions in the text input field
   - Receive instant, intelligent responses
   - Enjoy automated customer support!

### Usage Examples

**Sample Queries:**
- "What is your refund policy?"
- "Do you provide job assistance after course completion?"
- "What are the prerequisites for the advanced courses?"
- "How can I contact technical support?"
- "Are there any discounts available for students?"



