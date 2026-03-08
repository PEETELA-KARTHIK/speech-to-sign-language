import asyncio
from googletrans import Translator

# Initialize the translator
translator = Translator()

async def translate_text():
    # Hindi phrase
    hindi_text = 'Aap ka naam Kya hai?'
    # Telugu phrase
    telugu_text = 'mee peru enti?'

    # Translate Hindi to English
    translated_hindi = await translator.translate(hindi_text, src='hi', dest='en')
    print(f"Hindi: {hindi_text} -> English: {translated_hindi.text}")

    # Translate Telugu to English
    translated_telugu = await translator.translate(telugu_text, src='te', dest='en')
    print(f"Telugu: {telugu_text} -> English: {translated_telugu.text}")

# Run the async function
asyncio.run(translate_text())