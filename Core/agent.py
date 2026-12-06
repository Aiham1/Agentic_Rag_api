from Core.vector_store import search_documents
from Core.pdf_loader import pdf_extract
from Core.vision_extractor import extract_visual_data
from google import genai
from google.genai import types

def search_text_tools(query:str) -> str:
    """
    Searching indexed PDF text passages
    query:
    a foucsed keyword or semantic question for query
    Returns: 
    matching text excerpts formatted with page numbers
    """
    
    results=[]
    result = search_documents(query)
    if result:
        try:
            docs = result['documents'][0]
            metas = result['metadatas'][0]


            for doc,meta in zip(docs, metas):
                results.append(f"[Page {meta['page_number']}]:{doc}")

            if results:
                results = "\n---\n".join(results)
                
            else :
                results= 'No relevant text found'

        except Exception as e:
            print('Error:',e)

    return results

def inspect_page_visual(pdf_path:str , page_number:int)->str:
    """
    Inspect the page if contains any charts or visual data
    Args:
    pdf_path:
    the path for targeted pdf file
    page_number:
    the targeted page that need to be analyses
    Returns:
    the infomation that the targeted page contains 
    
    
    """
    
    try:
        pages = pdf_extract(pdf_path)
        if (1<=page_number<=len(pages)):
            visual_data = pages[page_number-1]['image']
        else:
            return f'Error: page{page_number} is out of range'

        analysis = extract_visual_data(visual_data)
        if analysis.has_visual_data:
            json_output = analysis.model_dump_json()

        else:
            return f'no chart or visual data found on that page'

    except Exception as e:
            print('Error:',e)
    
    return json_output


tools=[search_text_tools , inspect_page_visual]
models = ['gemini-3.8-flash','gemini-3.5-flash-lite']

def ask_agent(question:str,pdf_path:str)->str:
    client =genai.Client()
    config=types.GenerateContentConfig(
                system_instruction='Your a PDF analyzer , analyze this file. Always call search_text_tools first to locate relevant pages, call inspect_page_visual whenever a retrieved page reference charts, figures ,or tables , or lacks exact numbers in text. answer strictly from tool observations and cite [page X] for every claim',
                tools=tools,
                temperature=0.2,
                thinking_config=types.ThinkingConfig(thinking_level='low')
            )
        
    for model_name in models:
        try:
            response = client.models.generate_content(
                model=model_name,
                contents=f"Pdf file path {pdf_path}\n question:{question}",
                config=config
            )
            return response.text or 'No response generated'
        
        except Exception as e:
            return f"Agent Error: {e}"

    
    #return response.text or "No response generated"
    
    

    
