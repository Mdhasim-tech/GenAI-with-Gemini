from google import genai
from google.genai import types
from PIL import Image
from dotenv import load_dotenv

load_dotenv()

client=genai.Client()
response=client.models.generate_content(
    model="gemini-2.5-flash",
    config=types.GenerateContentConfig(
        temperature=0.2, # How creative the gemini answer should be
        thinking_config=types.ThinkingConfig(thinking_budget=-1), # Enable dynamic thinking
        system_instruction="You are a very good chef.When user asks you something keep your answer short and crisp about 5 lines!"), # Passing the context to the gemini
    contents="Hey i dont know anything about cooking where should i start from?" # The prompt
)

# Understanding images
image=Image.open("img.jpg")
response=client.models.generate_content(
    model="gemini-2.5-flash",
    config=types.GenerateContentConfig(
        thinking_config=types.ThinkingConfig(thinking_budget=0)
    ),
    contents=[image,"Tell me about this image"]
)

# Streaming responses
response=client.models.generate_content_stream(
    model="gemini-2.5-flash",
    contents="Explain how AI works"
)

for chunk in response:
    print(chunk.text,end="\n")

# Multi-turn conversation chat with history--watch out:Streaming can also be done here its there in the gemini api docs
chat=client.chats.create(model="gemini-2.5-flash")

response=chat.send_message("I have 2 dogs in my house.")
print(response.text)

response=chat.send_message("How many paws are in my house?")
print(response.text)

print(chat.get_history())

for message in chat.get_history():
    print(f'role - {message.role}',end=": ")
    print(message.parts[0].text)

clean_text=response.text.replace("*","") # As gemini response has some "*"
print(clean_text)