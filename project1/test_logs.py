#!/usr/bin/env python3
"""
로그 파일 읽기 테스트 스크립트
"""

from pathlib import Path

def main():
    log_file = Path("logs/access.log")
    
    if not log_file.exists():
        print(f"❌ 로그 파일을 찾을 수 없습니다: {log_file}")
        return
    
    print("=" * 70)
    print("🔍 로그 파일 정보")
    print("=" * 70)
    print(f"📁 파일 경로: {log_file.absolute()}")
    print(f"📊 파일 크기: {log_file.stat().st_size / 1024:.2f} KB")
    
    # 로그 파일 읽기 (제너레이터 방식)
    print("\n" + "=" * 70)
    print("📝 로그 내용 (첫 20줄)")
    print("=" * 70)
    
    line_count = 0
    error_count = 0
    info_count = 0
    warn_count = 0
    corrupted_count = 0
    
    with open(log_file, 'r', encoding='utf-8', errors='replace') as f:
        for i, line in enumerate(f, 1):
            line = line.strip()
            
            if not line:
                continue
            
            # 첫 20줄 출력
            if i <= 20:
                print(f"{i:3d} | {line}")
            
            # 통계 수집
            line_count += 1
            if '[ERROR]' in line:
                error_count += 1
            elif '[INFO]' in line:
                info_count += 1
            elif '[WARN]' in line:
                warn_count += 1
            elif '�' in line or len(line) < 10:
                corrupted_count += 1
    
    print("\n" + "=" * 70)
    print("📊 로그 통계")
    print("=" * 70)
    print(f"✅ 총 로그 라인 수: {line_count}")
    print(f"ℹ️  INFO 로그: {info_count}")
    print(f"⚠️  WARN 로그: {warn_count}")
    print(f"❌ ERROR 로그: {error_count}")
    print(f"🔧 깨진 로그: {corrupted_count}")
    print("=" * 70)

if __name__ == "__main__":
    main()

