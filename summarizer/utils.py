from google import genai
import os
import requests
from bs4 import BeautifulSoup
from dotenv import load_dotenv

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def get_ai_summary(text_content):
    try:
        safe_text = text_content[:4000] 
        response = client.models.generate_content(
            model='gemini-2.0-flash', 
            contents=f"Summarize this article. Use Markdown bold for titles and bullet points for details:\n\n{safe_text}"
        )
        return response.text
    except Exception as e:
        return f"AI Error: {str(e)}"

def scrape_article_text(url):
    try:
        headers = {'User-Agent': 'Mozilla/5.0'}
        response = requests.get(url, headers=headers, timeout=10)
        soup = BeautifulSoup(response.content, 'html.parser')
        for element in soup(["script", "style", "nav", "footer"]):
            element.extract()
        return soup.get_text(separator=' ', strip=True)
    except Exception:
        return ""