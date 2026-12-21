!pip install google-genai

from google import genai
from google.colab import userdata

api_key = userdata.get('GEMINI_API_KEY')
client = genai.Client(api_key=api_key)

MODEL_NAME = "gemini-3.5-flash-lite"

prompt = """「人工知能」をお題として、川柳を10個作ってください"""

response = client.models.generate_content(model = MODEL_NAME,
            contents = prompt)

print(response.text)
