from PIL import Image
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
from schemas.extraction import ChartAnalysis

load_dotenv()
client = genai.Client(api_key=os.getenv('GEMINI_API_KEY'))

def extract_visual_data(image: Image.Image)->ChartAnalysis:
    prompt = 'you are a Image Analyizer, analyse the image if it contain table , chart or graph and extract all the numbers that it contains accuratly. if yes set has_visual_data to true ,otherwise false'

    response = client.models.generate_content(model='gemini-3.6-flash',contents=[image,prompt],config=types.GenerateContentConfig(response_mime_type='application/json',response_schema=ChartAnalysis))
    validate = ChartAnalysis.model_validate_json(response.text)

    return validate