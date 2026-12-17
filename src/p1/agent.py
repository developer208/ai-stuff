
import os
from dotenv import load_dotenv
from groq import Groq
from pydantic import BaseModel
from pathlib import Path
import pymupdf as fitz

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
    max_tokens=10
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
    max_tokens=10
)

response2 = client.chat.completions.create(
    model=model_name,
    messages=messages2,
    temperature=1,
    max_tokens=10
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
    max_tokens=10
) 

usage = response4.usage
# print(f"Input tokens : {usage.prompt_tokens}, Completion tokens : {usage.completion_tokens}, Total Tokens : {usage.total_tokens} ")
# print(response4.choices[0].finish_reason) # length if limit exceed or stop if within max_token range

# Pydantic and json formatted ouput code

def pdf_to_string():

    pdf_path = Path(
        "/home/vedang/Desktop/ai/p1/src/data/Vedang_Mule_Mern_Resume.pdf"
    )

    text = ""

    with fitz.open(pdf_path) as pdf:

        for page in pdf:
            text += page.get_text("text") + "\n"

    return text

class Experience(BaseModel):
    company: str
    role: str
    start_date: str
    end_date: str

class Resume(BaseModel):
    name: str
    email: str
    phone: str
    skills: list[str]
    experience: list[Experience]


resume_format = Resume.model_json_schema() 


messages5 = [
    {
        "role": "system",
        "content": "You are a Hr of a company and you have to extract the resume data from the given resume pdf and convert it into json format using pydantic model"
    },
    {
        "role": "user",
        "content": f"""
        please evaluate the given resume
        {pdf_to_string()}      

        use format for response
        {resume_format} 
        """
    }
]

response5 = client.chat.completions.create(
    model=model_name,
    messages=messages5,
    temperature=1,
    response_format={
        "type": "json_object",
    }
)

resume_json = response5.choices[0].message.content
resume_data = Resume.model_validate_json(resume_json)
print(resume_data.name)
print(resume_data.email)
print(resume_data.phone)
print(resume_data.skills)
print(resume_data.experience)
