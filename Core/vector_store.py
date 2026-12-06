from Core.pdf_loader import pdf_extract
from typing import List,Dict , Any
import chromadb

def text_chunking(text:str , chunk_size:int = 500 ,overlap:int=100)->list[str]:
    list_of_chunks=[]
    for i in range(0 , len(text) , chunk_size-overlap):
        chunk = text[i:i+chunk_size]
        chunk = chunk.strip()
        list_of_chunks.append(chunk)

    return list_of_chunks

client = chromadb.PersistentClient(path='./chroma_db')
collection = client.get_or_create_collection(name='pdf_documents')
        


def store_pages(pages:List[Dict[str,Any]],source_name:str):
    documents=[]
    all_metadatas=[]
    all_ids=[]

    for page in pages:
        page_num = page['page_number']
        text = page['text']
        chunks = text_chunking(text)
        for id ,chunk in enumerate(chunks):
            documents.append(chunk)
            all_metadatas.append({'page_number':page_num , 'source_name':source_name})
            all_ids.append(f'{source_name}_p{page_num}_c{id}')

    if documents:
        collection.add(
            ids = all_ids,
            documents = documents,
            metadatas=all_metadatas
        )


def search_documents(query:str,n_results:int=3)->Dict[str,Any]:
    result = collection.query(
        query_texts=[query] , 
        n_results=n_results
    )

    return result

def clear_collection():
    global collection
    client.delete_collection(name=collection.name)
    collection = client.get_or_create_collection(name=collection.name)
    