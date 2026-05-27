import google.generativeai as genai
from config import API_KEY

genai.configure(api_key=API_KEY)


model = genai.GenerativeModel("gemini-2.5-flash")

def generate_essay(topic, style, symbols, language="English"):
    promt = f'''
    Напиши твір на тему: {topic}

Стиль тексту: {style}

Мова: {language}

Кількість символів: приблизно {symbols}

Вимоги:
- основний текст має бути українською мовою
- текст повинен бути природним
- без списків
- зв’язний текст
- так, ніби його писала людина
    '''
    
    response = model.generate_content(promt)
    
    return response.text