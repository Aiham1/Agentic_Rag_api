from fastapi import FastAPI
from pydantic import BaseModel

class QueryRequest(BaseModel):
    question:str
    pdf_path:str



class QueryResponse(BaseModel):
    answer:str