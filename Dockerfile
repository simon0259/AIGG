FROM python:3.13-slim

WORKDIR /app

# Poetry 설치
RUN pip install --no-cache-dir poetry


# 프로젝트 파일 복사
COPY pyproject.toml poetry.lock* README.md ./
RUN poetry install --no-interaction --no-ansi

COPY . .

CMD ["poetry", "run", "uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
