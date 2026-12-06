import fitz
from PIL import Image
from typing import List , Dict , Any

def pdf_extract(pdf_path:str)-> List[Dict[str , Any]]:
    doc = fitz.open(pdf_path)
    pages_data=[]

    for page_num , page in enumerate(doc):
        text = page.get_text('text')
        mat = fitz.Matrix(2.0,2.0)
        pix = page.get_pixmap(matrix=mat)
        img = Image.frombytes('RGB',[pix.width,pix.height],pix.samples)

        pages_data.append({
            'page_number':page_num+1,
            'text':text,
            'image':img
        })

    doc.close()
    return pages_data
