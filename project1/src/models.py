"""
Step 2: 데이터 파싱 및 모델링 (Data Model, NamedTuple)

목표:
    - 파이썬다운 객체 설계 및 매직 메서드 활용
    
요구사항:
    1. 로그 한 줄을 담을 LogEntry 객체를 정의하세요.
       (namedtuple 혹은 dataclass 권장)
       
    2. LogDataset 클래스를 만드세요:
       - 내부에 파싱된 LogEntry 리스트를 가집니다.
       - __len__: 전체 로그 개수 반환
       - __getitem__: 인덱싱 및 슬라이싱 지원
       - __iter__: for 문에서 순회 가능해야 함
       
    3. (선택) __add__를 구현하여 두 개의 LogDataset을 합칠 수 있게 
       만드세요.

LogEntry 필드 예시:
    - level: 로그 레벨 (INFO, WARN, ERROR)
    - timestamp: 타임스탬프 (문자열 또는 datetime)
    - user_id: 사용자 ID
    - path: 접근 경로 (또는 None)
    - message: 메시지 (또는 None)
    - status: HTTP 상태 코드

힌트:
    - from typing import NamedTuple
    - from dataclasses import dataclass
    - __len__은 len(self.entries) 반환
    - __getitem__은 self.entries[key] 반환 (슬라이싱도 지원)
    - __iter__는 iter(self.entries) 반환
"""

from typing import Optional, List, Iterator, Union
# TODO: 필요한 모듈을 import 하세요
# from typing import NamedTuple
# from dataclasses import dataclass


# TODO: LogEntry 정의
# 예시 1: NamedTuple 사용
# class LogEntry(NamedTuple):
#     level: str
#     timestamp: str
#     user_id: str
#     path: Optional[str]
#     message: Optional[str]
#     status: int

# 예시 2: dataclass 사용
# @dataclass
# class LogEntry:
#     level: str
#     timestamp: str
#     user_id: str
#     path: Optional[str] = None
#     message: Optional[str] = None
#     status: int = 0


class LogDataset:
    """
    로그 엔트리들의 컬렉션을 관리하는 클래스
    
    파이썬의 시퀀스 프로토콜을 구현하여 list처럼 사용할 수 있습니다.
    
    사용 예:
        dataset = LogDataset([entry1, entry2, entry3])
        print(len(dataset))           # __len__
        print(dataset[0])              # __getitem__ (인덱싱)
        print(dataset[1:3])            # __getitem__ (슬라이싱)
        for entry in dataset:          # __iter__
            print(entry)
    """
    
    def __init__(self, entries: Optional[List] = None):
        """
        Args:
            entries: LogEntry 객체들의 리스트
        """
        # TODO: 구현하세요
        pass
    
    def __len__(self) -> int:
        """
        전체 로그 개수 반환
        
        Returns:
            int: 로그 엔트리 개수
        """
        # TODO: 구현하세요
        pass
    
    def __getitem__(self, key: Union[int, slice]):
        """
        인덱싱 및 슬라이싱 지원
        
        Args:
            key: 인덱스 또는 슬라이스
        
        Returns:
            LogEntry 또는 LogDataset (슬라이싱의 경우)
        """
        # TODO: 구현하세요
        # 힌트: isinstance(key, slice)로 슬라이스인지 확인
        pass
    
    def __iter__(self) -> Iterator:
        """
        이터레이터 프로토콜 구현
        
        Yields:
            LogEntry: 각 로그 엔트리
        """
        # TODO: 구현하세요
        pass
    
    def __add__(self, other):
        """
        두 LogDataset을 합치기 (선택사항)
        
        Args:
            other: 다른 LogDataset
        
        Returns:
            LogDataset: 합쳐진 새로운 데이터셋
        """
        # TODO: 구현하세요 (선택사항)
        pass
    
    def __repr__(self) -> str:
        """객체의 문자열 표현"""
        return f"LogDataset(entries={len(self)} logs)"
    
    # 추가 유틸리티 메서드 (선택사항)
    def filter(self, predicate):
        """
        조건을 만족하는 엔트리만 필터링
        
        Args:
            predicate: 필터 함수 (entry -> bool)
        
        Returns:
            LogDataset: 필터링된 새로운 데이터셋
        """
        # TODO: 구현하세요 (선택사항)
        pass
    
    def map(self, transform):
        """
        각 엔트리에 변환 함수 적용
        
        Args:
            transform: 변환 함수 (entry -> entry)
        
        Returns:
            LogDataset: 변환된 새로운 데이터셋
        """
        # TODO: 구현하세요 (선택사항)
        pass

