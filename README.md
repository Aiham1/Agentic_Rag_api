# Agentic Multimodal PDF Analyizer

End to end Retrieval Augmented Generation (RAG) system that has ability to answer questions across both text heavy pages and complex visual elements(charts , tables and scanned documents) inside a PDF document. 

Instead of relying of purly text-embedding which fail when data is locked inside figures or scanned images. PDF Analyizer uses LLM calling agent that chooses between semantic vector search and on-demand visual pages inspection.


System Arch:


┌─────────────────────┐        HTTP (JSON / Multipart)        ┌─────────────────────────────┐
│   Streamlit UI      │ ────────────────────────────────────► │       FastAPI Backend       │
│     (app.py)        │ ◄──────────────────────────────────── │  (/health, /upload, /ask)   │
└─────────────────────┘                                       └──────────────┬──────────────┘
                                                                             │
                                                                             ▼
                                                              ┌─────────────────────────────┐
                                                              │     Gemini Tool-Calling     │
                                                              │            Agent            │
                                                              └──────┬───────────────┬──────┘
                                                                     │               │
                                            Semantic Text Search     │               │ Visual Fallback
                                                                     ▼               ▼
                                                          ┌────────────────┐   ┌────────────────────┐
                                                          │    ChromaDB    │   │   Gemini Vision +  │
                                                          │ (Vector Store) │   │  PyMuPDF Renderer  │
                                                          └────────────────┘   └────────────────────┘




QuickStart
1-Clone
2-Configure Environment Variables 
    copy .env.example to .env and add your LLM API

3- Run the Application (Two Terminals)
    Terminal 1- Start FastAPI Backend: uvicorn api:app --reload
    Terminal 2- Start Streamlit Frontend: streamlit run app.py