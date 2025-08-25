from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()
client = OpenAI(api_key = os.getenv("OPENAI_API_KEY"))

message = str(input("You: "))

response = client.chat.completions.create(
    model = "gpt-5",
    messages = [
        {'role':'user', 'content': message}
    ]
)

print("Stu Bot: ", response.choices[0].message.content)