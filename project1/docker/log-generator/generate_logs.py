#!/usr/bin/env python3
"""
로그 생성기 - The Log Master 과제용
무한 루프로 실시간 로그를 생성하며, 의도적인 인코딩 에러를 포함합니다.
"""

import random
import time
from datetime import datetime
import sys
import os

# 로그 레벨 및 비율 설정 (INFO: 70%, WARN: 20%, ERROR: 10%)
LOG_LEVELS = ['INFO'] * 70 + ['WARN'] * 20 + ['ERROR'] * 10

# 샘플 사용자 ID 풀
USER_IDS = [
    'A101', 'A102', 'A103', 'B201', 'B202', 'B203', 
    'C301', 'C302', 'C303', 'D401', 'D402', 'E501'
]

# 샘플 경로
PATHS = [
    '/product/shoes', '/product/shirts', '/product/pants', '/product/bags',
    '/cart', '/checkout', '/payment', '/mypage', '/orders', '/wishlist',
    '/search', '/category/fashion', '/category/sports', '/help', '/about'
]

# 상태 코드
STATUS_CODES = {
    'INFO': [200, 201, 204],
    'WARN': [400, 401, 403, 404],
    'ERROR': [500, 502, 503, 504]
}

# 에러 메시지
ERROR_MESSAGES = [
    'Connection Refused by DB',
    'Timeout Exception',
    'Out of Memory',
    'Null Pointer Exception',
    'Service Unavailable'
]

# 깨진 문자열 샘플 (인코딩 에러 유발용)
CORRUPTED_STRINGS = [
    '��',
    '���',
    '\xff\xfe',
    '��������',
    '<?xml version="1.0"?>��'
]


def generate_log_line():
    """단일 로그 라인 생성"""
    level = random.choice(LOG_LEVELS)
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    user_id = random.choice(USER_IDS)
    status = random.choice(STATUS_CODES[level])
    
    # 1% 확률로 깨진 문자열 삽입
    if random.random() < 0.01:
        return random.choice(CORRUPTED_STRINGS) + '\n'
    
    # ERROR 레벨인 경우 에러 메시지 포함
    if level == 'ERROR':
        msg = random.choice(ERROR_MESSAGES)
        return f'[{level}] {timestamp} | User:{user_id} | Msg:{msg} | {status}\n'
    else:
        path = random.choice(PATHS)
        return f'[{level}] {timestamp} | User:{user_id} | Path:{path} | {status}\n'


def main():
    """메인 루프 - 실시간으로 로그 생성"""
    # Docker 환경에서는 /logs, 로컬에서는 logs/ 사용
    log_dir = os.getenv('LOG_DIR', 'logs')
    log_file = os.path.join(log_dir, 'access.log')
    
    # 로그 디렉토리 확인
    os.makedirs(log_dir, exist_ok=True)
    
    print(f'Log Generator Started. Writing to {log_file}')
    print('Press Ctrl+C to stop...')
    
    try:
        with open(log_file, 'a', encoding='utf-8', errors='replace') as f:
            counter = 0
            while True:
                # 1초당 5~10줄 생성
                num_lines = random.randint(5, 10)
                for _ in range(num_lines):
                    log_line = generate_log_line()
                    f.write(log_line)
                    counter += 1
                    
                    # 콘솔에도 출력 (100줄마다)
                    if counter % 100 == 0:
                        print(f'Generated {counter} log lines...', flush=True)
                
                # 파일 버퍼 플러시
                f.flush()
                
                # 1초 대기
                time.sleep(1)
                
    except KeyboardInterrupt:
        print(f'\nLog Generator Stopped. Total lines generated: {counter}')
        sys.exit(0)
    except Exception as e:
        print(f'Error: {e}')
        sys.exit(1)


if __name__ == '__main__':
    main()

