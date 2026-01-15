# The Log Master - Log Generator Container
FROM python:3.11-slim

# 작업 디렉토리 설정
WORKDIR /app

# 로그 생성 스크립트 복사
COPY generate_logs.py /app/generate_logs.py

# 실행 권한 부여
RUN chmod +x /app/generate_logs.py

# 로그 디렉토리 생성
RUN mkdir -p /logs

# 컨테이너 시작 시 로그 생성기 실행
ENTRYPOINT ["python", "/app/generate_logs.py"]

