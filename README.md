# AI 응용 서비스 개발 프로젝트

충북대학교 2026 겨울학기 「AI 응용 서비스 개발 프로젝트」 실습 저장소입니다.
OpenAI API → Agents SDK → LangChain → LangGraph 순서로 고객문의 AI 에이전트를 만들어 갑니다.

## 개발 환경

| 항목 | 버전 |
| --- | --- |
| OS | macOS (Apple Silicon) |
| Python | 3.12 (conda 가상환경 `agent`) |
| 주요 패키지 | openai, python-dotenv, streamlit, fastapi, uvicorn, pydantic |

## 설치

```bash
conda create -n agent python=3.12 -y
conda activate agent
pip install openai python-dotenv streamlit "fastapi[standard]" uvicorn
```

프로젝트 루트에 `.env` 파일을 만들고 API 키를 넣습니다. `.env`는 `.gitignore`에 등록되어 있어 저장소에 올라가지 않습니다.

```
OPENAI_API_KEY=sk-...
```

## 실습 파일

| 파일 | 내용 | 실행 |
| --- | --- | --- |
| `env_test.py` | python-dotenv로 `.env` 읽기 | `python env_test.py` |
| `st_app.py` | Streamlit 채팅 UI | `streamlit run st_app.py` |
| `asgi_app.py` | 순수 ASGI 앱 | `uvicorn asgi_app:app --reload` |
| `main.py` | FastAPI GET/POST, Pydantic 검증 | `uvicorn main:app --reload` → `/docs` |
| `api_test.py` | OpenAI Responses API 호출 | `python api_test.py` |
| `pydantic_test.py` | `responses.parse()`로 문의 분류 구조화 출력 | `python pydantic_test.py` |

## 진행 기록

- [x] 1회차: 환경설정 (conda, .env, FastAPI, OpenAI API, Pydantic, git)
- [ ] LLM 기본 개념과 OpenAI API
- [ ] Function Calling
- [ ] RAG
- [ ] LangChain / LangGraph Multi-Agent
