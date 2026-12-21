from dotenv import load_dotenv, dotenv_values
import os

load_dotenv()  # 현재(또는 상위) 폴더의 .env를 찾아 os.environ에 올림

api_key = os.getenv("OPENAI_API_KEY")
debug = os.getenv("DEBUG", "False").lower() == "true"

print("키 앞 4글자:", api_key[:4] if api_key else None)
print("DEBUG:", debug)
print("dotenv_values:", dotenv_values())  # 환경변수는 안 건드리고 dict로만 반환
