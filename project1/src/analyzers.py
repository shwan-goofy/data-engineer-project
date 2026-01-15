"""
Step 4: 집계 및 분석 (Dict, Set, Counter)

목표:
    - 고성능 자료구조 활용
    
요구사항:
    1. collections.Counter를 사용하여:
       - 시간대별(시간 단위) 요청 수 계산
       - 상태 코드(200, 404, 500 등) 빈도 계산
    
    2. set을 사용하여:
       - 중복 없는 유니크 사용자 ID(UV) 목록 추출
    
    3. defaultdict를 사용하여:
       - Path별로 접근한 User ID 리스트를 그룹핑
       예: {"/product/shoes": ["A101", "C303"], ...}

힌트:
    - from collections import Counter, defaultdict
    - Counter는 iterable을 받아서 자동으로 카운팅
    - defaultdict(list)는 키가 없어도 자동으로 빈 리스트 생성
    - set은 중복을 자동으로 제거

사용 예:
    results = analyze_logs(dataset)
    print(results['hourly_requests'])
    print(results['status_distribution'])
    print(results['unique_users'])
    print(results['path_users'])
"""

from collections import Counter, defaultdict
from typing import Dict, List, Set, Any
# TODO: 필요한 모듈을 import 하세요
# from models import LogDataset, LogEntry


def analyze_logs(dataset) -> Dict[str, Any]:  # dataset: LogDataset
    """
    로그 데이터셋을 분석하여 다양한 통계를 반환
    
    Args:
        dataset: LogDataset 객체
    
    Returns:
        dict: 분석 결과
            - total_count: 총 로그 개수
            - hourly_requests: 시간대별 요청 수 (Counter)
            - status_distribution: 상태 코드별 빈도 (Counter)
            - unique_users: 유니크 사용자 ID 집합 (set)
            - unique_user_count: 유니크 사용자 수 (int)
            - path_users: 경로별 사용자 목록 (defaultdict)
            - error_count: 에러 로그 개수 (status >= 500)
    """
    # TODO: 구현하세요
    
    # 예시 구조:
    results = {
        'total_count': 0,
        'hourly_requests': Counter(),
        'status_distribution': Counter(),
        'unique_users': set(),
        'unique_user_count': 0,
        'path_users': defaultdict(list),
        'error_count': 0,
    }
    
    # TODO: dataset을 순회하면서 각 통계 계산
    # for entry in dataset:
    #     ...
    
    return results


def count_by_hour(dataset) -> Counter:  # dataset: LogDataset
    """
    시간대별 요청 수를 카운팅
    
    Args:
        dataset: LogDataset 객체
    
    Returns:
        Counter: {hour: count} 형태
        예: {9: 150, 10: 200, 11: 180, ...}
    """
    # TODO: 구현하세요
    pass


def count_by_status(dataset) -> Counter:  # dataset: LogDataset
    """
    상태 코드별 빈도를 카운팅
    
    Args:
        dataset: LogDataset 객체
    
    Returns:
        Counter: {status_code: count} 형태
        예: {200: 500, 404: 50, 500: 10, ...}
    """
    # TODO: 구현하세요
    pass


def get_unique_users(dataset) -> Set[str]:  # dataset: LogDataset
    """
    유니크한 사용자 ID 집합을 반환
    
    Args:
        dataset: LogDataset 객체
    
    Returns:
        set: 유니크 사용자 ID 집합
        예: {'A101', 'B202', 'C303', ...}
    """
    # TODO: 구현하세요
    pass


def group_users_by_path(dataset) -> Dict[str, List[str]]:  # dataset: LogDataset
    """
    경로별로 접근한 사용자 ID를 그룹핑
    
    Args:
        dataset: LogDataset 객체
    
    Returns:
        dict: {path: [user_ids]} 형태
        예: {
            "/product/shoes": ["A101", "C303", "A101"],
            "/cart": ["B202", "D401"],
            ...
        }
    """
    # TODO: 구현하세요
    # 힌트: defaultdict(list) 사용
    pass


def get_top_paths(dataset, n: int = 10) -> List[tuple]:  # dataset: LogDataset
    """
    가장 많이 접근한 경로 상위 N개를 반환
    
    Args:
        dataset: LogDataset 객체
        n: 반환할 개수
    
    Returns:
        list: [(path, count), ...] 형태
    """
    # TODO: 구현하세요 (선택사항)
    # 힌트: Counter.most_common(n) 사용
    pass


def calculate_error_rate(dataset) -> float:  # dataset: LogDataset
    """
    전체 요청 대비 에러(500+) 비율 계산
    
    Args:
        dataset: LogDataset 객체
    
    Returns:
        float: 에러 비율 (0.0 ~ 1.0)
    """
    # TODO: 구현하세요 (선택사항)
    pass


def print_analysis_results(results: Dict[str, Any]) -> None:
    """
    분석 결과를 보기 좋게 출력
    
    Args:
        results: analyze_logs()의 반환값
    """
    # TODO: 구현하세요
    # 결과를 보기 좋은 형태로 출력하는 유틸리티 함수
    
    print("=" * 60)
    print("📊 로그 분석 결과")
    print("=" * 60)
    
    # TODO: 각 통계를 출력
    # 예:
    # print(f"\n✅ 총 로그 개수: {results['total_count']:,}")
    # print(f"✅ 유니크 사용자 수: {results['unique_user_count']}")
    # ...
    
    pass

