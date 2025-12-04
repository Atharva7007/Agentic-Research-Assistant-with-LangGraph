\# Agentic Research Assistant 🤖



An intelligent RAG-based research agent that answers questions using your own documents (PDFs) or the web.



Built with \*\*LangGraph\*\*, \*\*Google Gemini\*\*, and \*\*Streamlit\*\*.



\## 🚀 Features



\* \*\*Smart Routing:\*\* The agent decides whether to use your PDF or search the web based on your question.

\* \*\*RAG (Retrieval-Augmented Generation):\*\* Upload any PDF to chat with it instantly.

\* \*\*Agentic Search:\*\* Falls back to \*\*Tavily Search\*\* for real-time information (e.g., stock prices, weather).

\* \*\*In-Memory Vector Store:\*\* Uses ChromaDB for fast, local document processing.



\## 🛠️ Tech Stack



\* \*\*Core:\*\* Python 3.10+

\* \*\*Orchestration:\*\* LangChain \& LangGraph

\* \*\*LLM:\*\* Google Gemini 1.5 Flash

\* \*\*Vector DB:\*\* ChromaDB (Local/In-Memory)

\* \*\*Tools:\*\* Tavily Search API

\* \*\*UI:\*\* Streamlit



\## 📦 Setup \& Installation



1\.  \*\*Clone the repository:\*\*

&nbsp;   ```bash

&nbsp;   git clone \[https://github.com/your-username/Agentic-Research-Assistant.git](https://github.com/your-username/Agentic-Research-Assistant.git)

&nbsp;   cd Agentic-Research-Assistant

&nbsp;   ```



2\.  \*\*Create a virtual environment:\*\*

&nbsp;   ```bash

&nbsp;   conda create -n agentic\_env python=3.10 -y

&nbsp;   conda activate agentic\_env

&nbsp;   ```



3\.  \*\*Install dependencies:\*\*

&nbsp;   ```bash

&nbsp;   pip install -r requirements.txt

&nbsp;   ```



4\.  \*\*Set up API Keys:\*\*

&nbsp;   Create a `.env` file in the root directory and add your keys:

&nbsp;   ```env

&nbsp;   GOOGLE\_API\_KEY="your\_google\_ai\_key"

&nbsp;   TAVILY\_API\_KEY="your

