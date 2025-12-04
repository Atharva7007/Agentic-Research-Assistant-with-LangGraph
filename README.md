# Agentic Research Assistant 🤖

An intelligent RAG-based research agent that answers questions using your own documents (PDFs) or the web.

Built with **LangGraph**, **Google Gemini**, and **Streamlit**.

## Features

* **Smart Routing:** The agent decides whether to use your PDF or search the web based on your question.
* **RAG (Retrieval-Augmented Generation):** Upload any PDF to chat with it instantly.
* **Agentic Search:** Falls back to **Tavily Search** for real-time information (e.g., stock prices, weather).
* **In-Memory Vector Store:** Uses ChromaDB for fast, local document processing.

## 🛠️ Tech Stack

* **Core:** Python 3.10+
* **Orchestration:** LangChain & LangGraph
* **LLM:** Google Gemini 2.0 Flash
* **Vector DB:** ChromaDB (Local/In-Memory)
* **Tools:** Tavily Search API
* **UI:** Streamlit

## Setup & Installation

1.  **Clone the repository:**
    ```bash
    git clone [https://github.com/your-username/Agentic-Research-Assistant.git](https://github.com/your-username/Agentic-Research-Assistant.git)
    cd Agentic-Research-Assistant
    ```

2.  **Create a virtual environment:**
    ```bash
    conda create -n agentic_env python=3.10 -y
    conda activate agentic_env
    ```

3.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Set up API Keys:**
    Create a `.env` file in the root directory and add your keys:
    ```env
    GOOGLE_API_KEY="your_google_ai_key"
    TAVILY_API_KEY="your_tavily_key"
    ```

## Usage

1.  **Run the application:**
    ```bash
    streamlit run app.py
    ```

2.  **Interact:**
    * Open the browser link (usually `http://localhost:8501`).
    * Upload a PDF in the sidebar.
    * Ask questions! The agent will prioritize the PDF but switch to the web if needed.

## Project Structure

* `app.py`: Streamlit frontend interface.
* `agent_backend.py`: The LangGraph agent logic and tool definitions.
* `rag_engine.py`: PDF ingestion and vector database creation.
* `requirements.txt`: Python dependencies.

---
*Built as a rapid prototype to explore Agentic AI patterns.*
