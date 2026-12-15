
import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

# models = client.models.list()
model_name = os.getenv("GROQ_MODEL_NAME")

# for model in models.data:
#     print(model.id)

response = client.chat.completions.create(
    model=model_name,
    messages=[
        {
            "role": "system",
            "content": "You are a helpful AI assistant."
        },
        {
            "role": "user",
            "content": "Who is Narendra Modi"
        }
    ],
    temperature=0.7,
    max_tokens=1000
)

print(response.choices[0].message.content)
