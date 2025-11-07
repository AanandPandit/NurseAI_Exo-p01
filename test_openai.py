import os
from openai import OpenAI

# the newest OpenAI model is "gpt-5" which was released August 7, 2025.
# do not change this unless explicitly requested by the user

OPENAI_API_KEY = os.environ.get("OPENAI_API_KEY")
client = OpenAI(api_key=OPENAI_API_KEY)

try:
    print("Testing OpenAI gpt-5 integration...")
    response = client.chat.completions.create(
        model="gpt-5",
        messages=[
            {"role": "system", "content": "You are a caring AI nurse."},
            {"role": "user", "content": "Say hello warmly"}
        ],
        max_completion_tokens=100
    )
    print("SUCCESS!")
    print("Response:", response.choices[0].message.content)
except Exception as e:
    print("ERROR:", str(e))
    print("Type:", type(e))
