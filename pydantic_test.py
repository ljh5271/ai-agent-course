from typing import Literal
from dotenv import load_dotenv
from openai import OpenAI
from pydantic import BaseModel, Field, ValidationError

load_dotenv()
client = OpenAI()

# 1) 33·35쪽: 모델 정의와 검증
class Inquiry(BaseModel):
    category: Literal["배송", "환불", "상품문의", "기타"]   # 값 제한
    urgency: int = Field(ge=1, le=5, description="긴급도 1~5")
    summary: str = Field(max_length=50)

try:
    Inquiry(category="배송", urgency=9, summary="테스트")
except ValidationError as e:
    print("검증 실패 예시:", e.errors()[0]["msg"])

# 2) 34쪽: LLM 응답을 Pydantic 객체로 바로 받기
response = client.responses.parse(
    model="gpt-4o-mini",
    input="어제 주문한 신발이 아직도 안 왔어요. 내일 여행 가야 해서 급해요!",
    text_format=Inquiry,
)
inq = response.output_parsed
print("객체:", inq)
print("dict:", inq.model_dump())
print("JSON:", inq.model_dump_json())
