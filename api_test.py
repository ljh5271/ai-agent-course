from dotenv import load_dotenv
from openai import OpenAI
import os

load_dotenv()
key = os.getenv("OPENAI_API_KEY", "")
print("키 형식:", key[:3] + "..." + key[-4:] if len(key) > 10 else "키가 비어 있음")

client = OpenAI()  # OPENAI_API_KEY 환경변수를 자동으로 읽음

response = client.responses.create(
    model="gpt-4o-mini",
    input="한 문장으로 자기소개해줘."
)
print("응답:", response.output_text)
print("토큰:", response.usage.input_tokens, "+", response.usage.output_tokens)
