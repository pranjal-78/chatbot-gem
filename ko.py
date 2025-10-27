import os
from dotenv import load_dotenv
import google.generativeai as genai

# load 
load_dotenv()
api_key=os.getenv("gemini key")
if not api_key:
    raise ValueError("")

#configure
genai.configure(api_key=api_key)
# model
model_name=genminis
