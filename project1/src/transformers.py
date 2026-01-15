"""
Step 3: 데이터 정제 및 변환 (Functional Programming)

목표:
    - 계산(순수 함수)과 액션(부작용)의 분리
    
요구사항:
    1. 순수 함수로만 구성된 변환 모듈을 만드세요:
       - parse_line(line: str) -> LogEntry: 문자열을 객체로 변환
       - filter_error(entry: LogEntry) -> bool: 상태 코드가 500 이상인 것만 필터링
       - mask_user_id(entry: LogEntry) -> LogEntry: 개인정보 보호를 위해 User ID 일부 마스킹
    
    2. 위 함수들을 map, filter 혹은 리스트 컴프리헨션을 사용하여 
       데이터에 적용하세요.
    
    3. functools.partial을 사용하여 parse_line 함수의 구분자(delimiter) 
       설정을 고정하여 재사용성을 높여보세요.

순수 함수 원칙:
    - 동일한 입력에 대해 항상 동일한 출력
    - 외부 상태를 변경하지 않음 (부작용 없음)
    - 외부 상태에 의존하지 않음

힌트:
    - 정규식 사용: import re
    - 로그 포맷: [LEVEL] YYYY-MM-DD HH:MM:SS | User:XXX | Path:YYY | STATUS
    - LogEntry는 immutable하게 만드는 것을 권장 (NamedTuple 또는 frozen dataclass)
"""

import re
from typing import Optional
# TODO: 필요한 모듈을 import 하세요
# from functools import partial
# from models import LogEntry


# 로그 파싱용 정규식 패턴 (예시)
# INFO/WARN 포맷: [LEVEL] TIMESTAMP | User:ID | Path:PATH | STATUS
LOG_PATTERN_NORMAL = r'\[(\w+)\]\s+([\d\-:\s]+)\s+\|\s+User:(\w+)\s+\|\s+Path:([^\|]+)\s+\|\s+(\d+)'

# ERROR 포맷: [ERROR] TIMESTAMP | User:ID | Msg:MESSAGE | STATUS
LOG_PATTERN_ERROR = r'\[(\w+)\]\s+([\d\-:\s]+)\s+\|\s+User:(\w+)\s+\|\s+Msg:([^\|]+)\s+\|\s+(\d+)'


def parse_line(line: str) -> Optional:  # Optional[LogEntry]
    """
    로그 라인을 파싱하여 LogEntry 객체로 변환하는 순수 함수
    
    Args:
        line: 로그 라인 문자열
    
    Returns:
        LogEntry 또는 None (파싱 실패 시)
    
    예시:
        line = "[INFO] 2024-01-15 10:00:01 | User:A101 | Path:/product/shoes | 200"
        entry = parse_line(line)
    """
    # TODO: 구현하세요
    # 힌트:
    # 1. 정규식으로 로그 패턴 매칭
    # 2. INFO/WARN과 ERROR 포맷을 각각 처리
    # 3. 파싱 실패 시 None 반환
    # 4. LogEntry 객체 생성하여 반환
    pass


def filter_error(entry) -> bool:  # entry: LogEntry
    """
    에러 로그만 필터링하는 순수 함수 (상태 코드 500 이상)
    
    Args:
        entry: LogEntry 객체
    
    Returns:
        bool: 에러 로그이면 True, 아니면 False
    
    사용 예:
        errors = [e for e in entries if filter_error(e)]
        또는
        errors = filter(filter_error, entries)
    """
    # TODO: 구현하세요
    pass


def filter_by_status(entry, min_status: int = 400) -> bool:
    """
    특정 상태 코드 이상만 필터링하는 순수 함수
    
    Args:
        entry: LogEntry 객체
        min_status: 최소 상태 코드
    
    Returns:
        bool: 조건을 만족하면 True
    """
    # TODO: 구현하세요 (선택사항)
    pass


def mask_user_id(entry):  # entry: LogEntry -> LogEntry
    """
    개인정보 보호를 위해 User ID를 마스킹하는 순수 함수
    
    Args:
        entry: LogEntry 객체
    
    Returns:
        LogEntry: User ID가 마스킹된 새로운 LogEntry
    
    예시:
        A101 -> A***
        B202 -> B***
    
    힌트:
        - NamedTuple의 경우 _replace() 메서드 사용
        - dataclass의 경우 replace() 함수 사용 (from dataclasses import replace)
    """
    # TODO: 구현하세요
    pass


def extract_hour(entry) -> int:
    """
    타임스탬프에서 시간(hour)을 추출하는 순수 함수
    
    Args:
        entry: LogEntry 객체
    
    Returns:
        int: 시간 (0-23)
    
    힌트:
        timestamp 형식: "2024-01-15 10:00:01"
        문자열 슬라이싱 또는 split() 사용
    """
    # TODO: 구현하세요 (선택사항)
    pass


# functools.partial 활용 예시 (선택사항)
# 특정 설정으로 고정된 파서 함수 만들기
def create_parser(pattern: str = LOG_PATTERN_NORMAL):
    """
    특정 패턴으로 고정된 파서 함수를 생성
    
    Args:
        pattern: 정규식 패턴
    
    Returns:
        function: 파싱 함수
    """
    # TODO: functools.partial 사용 예시 (선택사항)
    pass

