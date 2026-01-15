#!/usr/bin/env python3
"""
The Log Master - 메인 파이프라인
대용량 로그 정제 및 분석 파이프라인 실행

사용법:
    python src/main.py
"""

import os
from pathlib import Path

# TODO: 아래 모듈들을 구현한 후 import를 활성화하세요
# from loader import load_logs  # 또는 FileLoader 클래스
# from models import LogDataset, LogEntry
# from transformers import parse_line, filter_error, mask_user_id
# from analyzers import analyze_logs


def main():
    """
    메인 파이프라인 실행
    
    TODO: 아래 단계를 순서대로 구현하세요
    
    Step 1: 파일 로딩 (loader.py)
        - logs/access.log 파일을 메모리 효율적으로 읽기
        - 제너레이터를 사용하여 한 줄씩 반환
        - 인코딩 에러 처리
    
    Step 2: 데이터 파싱 및 모델링 (models.py)
        - LogEntry 객체로 각 로그 라인 변환
        - LogDataset 클래스로 로그 컬렉션 관리
        - __len__, __getitem__, __iter__ 구현
    
    Step 3: 데이터 정제 및 변환 (transformers.py)
        - parse_line: 문자열 → LogEntry 변환
        - filter_error: 에러 로그만 필터링
        - mask_user_id: 개인정보 마스킹
    
    Step 4: 집계 및 분석 (analyzers.py)
        - Counter로 시간대별/상태 코드별 집계
        - set으로 유니크 사용자(UV) 추출
        - defaultdict로 경로별 사용자 그룹핑
    """
    
    print("=" * 60)
    print("The Log Master Pipeline Started...")
    print("=" * 60)
    
    # 로그 파일 경로 확인
    log_file = Path(__file__).parent.parent / "logs" / "access.log"
    
    if not log_file.exists():
        print(f"[ERROR] 로그 파일을 찾을 수 없습니다: {log_file}")
        print("먼저 Docker 컨테이너를 실행하여 로그를 생성하세요:")
        print("  cd docker && docker-compose up -d")
        return
    
    print(f"[INFO] 로그 파일: {log_file}")
    print(f"[INFO] 파일 크기: {log_file.stat().st_size / 1024:.2f} KB")
    print()
    
    # ========================================
    # TODO: 여기서부터 구현을 시작하세요
    # ========================================
    
    # Step 1: 로그 파일 로딩
    print("[Step 1] 로그 파일 로딩 중...")
    # TODO: loader.py의 FileLoader 또는 load_logs 함수 사용
    # 예: log_lines = load_logs(log_file)
    
    # Step 2: 로그 파싱 및 데이터셋 구축
    print("[Step 2] 로그 파싱 및 데이터셋 구축 중...")
    # TODO: models.py의 LogEntry와 LogDataset 사용
    # 예: dataset = LogDataset(log_lines)
    
    # Step 3: 데이터 정제
    print("[Step 3] 데이터 정제 중...")
    # TODO: transformers.py의 함수들 사용
    # 예: filtered_dataset = dataset.filter(filter_error)
    
    # Step 4: 데이터 분석 및 집계
    print("[Step 4] 데이터 분석 및 집계 중...")
    # TODO: analyzers.py의 분석 함수 사용
    # 예: results = analyze_logs(dataset)
    
    # ========================================
    # 결과 출력 예시
    # ========================================
    print()
    print("=" * 60)
    print("분석 결과")
    print("=" * 60)
    
    # TODO: 실제 분석 결과 출력
    print("[예시] 총 로그 개수: ???")
    print("[예시] 유니크 사용자 수: ???")
    print("[예시] 에러 로그 수: ???")
    print("[예시] 가장 많이 접근한 경로: ???")
    
    print()
    print("=" * 60)
    print("파이프라인 완료!")
    print("=" * 60)


if __name__ == "__main__":
    main()

