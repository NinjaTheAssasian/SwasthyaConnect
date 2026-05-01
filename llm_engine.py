import google.generativeai as genai
#import os
#from dotenv import load_dotenv

#load_dotenv()
GEMINI_API_KEY="AIzaSyCgkl8RyDyhtVgauKWtzkmMAHiIuEiLyR4"
#genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("models/gemini-flash-latest")
def analyze_symptoms(symptoms):

    prompt = f"""
You are a medical assistant.

A user reports the following symptoms:
{symptoms}

Provide:

1. Possible mild conditions
2. Home remedies
3. Over-the-counter medicines (generic names only)
4. Warning signs that require seeing a doctor
5. Name and location of nearby hospital and medical store.

Respond in this format:

Condition:
Home Remedies:
Medicines:
Doctor Warning Signs:
"""

    response = model.generate_content(prompt)

    return response.text
