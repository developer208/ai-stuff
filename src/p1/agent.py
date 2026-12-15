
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

# print(response.choices[0].message.content)


# role= system and temperature

message1={
    "role":"system",
    "content":"Hi i am a fresher"
}
message2={
    "role":"system",
    "content":"Hi i am a computer science phd holder"
}
message3 = {
    "role" : "user",
    "content" : "what is artificial inteligence"
}
messages1=[message1,message3]
messages2=[message2,message3]

response1 = client.chat.completions.create(
    model=model_name,
    messages=messages1,
    temperature=1,
    max_tokens=500
)

response2 = client.chat.completions.create(
    model=model_name,
    messages=messages2,
    temperature=1,
    max_tokens=500
)

# print(response1.choices[0].message.content)
# print("===================================")
# print(response2.choices[0].message.content)


# temperature

less_creative = 0.1
more_creative = 2
response3 = client.chat.completions.create(
    model=model_name,
    messages=[{
        "role": "user",
        "content": "i launched food delivary app in india suggest me only one name for my app"
    }],
    temperature= more_creative # less_creative
)

# print(response3.choices[0].message.content,"<--->",response3.choices[0].finish_reason)

# tokenization and tokens usage and limitations 

response4 = client.chat.completions.create(
    model= model_name,
    messages=[
        {
            "role": "user",
            "content": "how indian currency performing against us dollar"
        }
    ],
    temperature=1,
    max_tokens=1000
) 

usage = response4.usage
# print(f"Input tokens : {usage.prompt_tokens}, Completion tokens : {usage.completion_tokens}, Total Tokens : {usage.total_tokens} ")
# print(response4.choices[0].finish_reason) # length if limit exceed or stop if within max_token range