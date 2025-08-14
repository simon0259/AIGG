
# kinggodsimon

FastAPI + LangChain 기반 챗봇 백엔드 프로젝트입니다.

- Python 3.13
- Poetry로 의존성 관리
- Docker/Docker Compose 지원

## 실행 방법

1. 환경변수 파일(.env)에 API 키를 입력
2. `docker compose up --build` 명령어로 실행
3. http://0.0.0.0:8000/docs

## 주요 엔드포인트
- GET / : 서버 상태 확인
- POST /chat : 챗봇 대화

