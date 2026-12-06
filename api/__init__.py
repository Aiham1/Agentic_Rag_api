from dotenv import load_dotenv
load_dotenv()
from fastapi import FastAPI
import os
from fastapi import UploadFile , File , HTTPException
from Core.pdf_loader import pdf_extract
from Core.vector_store import store_pages , clear_collection
from Core.agent import ask_agent
from schemas import pydantic_request 

app = FastAPI(title='Agentic RAG API')

@app.get('/health')
def status():
    return {'status':'OK'}

@app.post('/upload')
def upload_file(file:UploadFile=File(...)):
    if not file.filename.lower().endswith('.pdf'):
        raise HTTPException(status_code=400 , detail='Only PDF file are supported')
    else:
        os.makedirs('data',exist_ok=True)
        save_path = os.path.join('data',file.filename)
        with open(save_path,'wb')as f:
            f.write(file.file.read())
        
        clear_collection()
        pages = pdf_extract(save_path)
        store_pages(pages,source_name=file.filename)
        return {'filename':file.filename,
                'pdf_path':save_path,
                'page_indexed':len(pages)}



@app.post('/ask',response_model=pydantic_request.QueryResponse)
def ask_question(payload:pydantic_request.QueryRequest):
    if not payload.question.strip():
        raise HTTPException(status_code=400 , detail='Question cannot be empty')
    if not os.path.exists(payload.pdf_path):
        raise HTTPException(status_code=404 , detail='PDF file not found')

    answer = ask_agent(payload.question,payload.pdf_path)

    return pydantic_request.QueryResponse(answer=answer)
    