"""
Step 1: 데이터 수집기 구현 (Text & Bytes, Generators)

목표:
    - 메모리를 효율적으로 사용하며 인코딩 문제를 방어합니다.
    
요구사항:
    1. FileLoader 클래스나 제너레이터 함수를 만드세요.
    2. 파일을 한 번에 읽지 말고(read), 제너레이터(yield)를 사용하여 
       한 줄씩 반환해야 합니다.
    3. 파일을 읽을 때 utf-8로 디코딩하되, 깨진 문자가 있어도 
       파이프라인이 멈추지 않도록 errors 파라미터를 적절히 처리하세요.
       (힌트: errors='replace', 'ignore', 'backslashreplace' 등)
    4. 유니코드 샌드위치 원칙을 지켜, 입력 시점에 바로 str로 변환하여 
       내보내세요.

예시 사용법:
    # 방법 1: 제너레이터 함수
    for line in load_logs('logs/access.log'):
        print(line)
    
    # 방법 2: FileLoader 클래스
    loader = FileLoader('logs/access.log')
    for line in loader:
        print(line)

힌트:
    - with open(file, 'r', encoding='utf-8', errors='???') as f:
    - yield를 사용하면 메모리에 전체 파일을 올리지 않아도 됩니다.
    - 빈 줄이나 공백만 있는 줄은 건너뛰는 것도 좋은 전략입니다.
"""

# TODO: 학생이 구현
# 아래는 구현 예시 구조입니다. 필요에 따라 수정하세요.

def load_logs(filepath, encoding='utf-8', errors='replace'):
    """
    로그 파일을 한 줄씩 읽는 제너레이터 함수
    
    Args:
        filepath: 로그 파일 경로
        encoding: 파일 인코딩 (기본값: utf-8)
        errors: 인코딩 에러 처리 방법 (기본값: replace)
    
    Yields:
        str: 로그 파일의 각 줄 (개행 문자 제거됨)
    """
    # TODO: 구현하세요
    pass


class FileLoader:
    """
    파일을 메모리 효율적으로 읽는 로더 클래스
    
    사용 예:
        loader = FileLoader('logs/access.log')
        for line in loader:
            process(line)
    """
    
    def __init__(self, filepath, encoding='utf-8', errors='replace'):
        """
        Args:
            filepath: 로그 파일 경로
            encoding: 파일 인코딩 (기본값: utf-8)
            errors: 인코딩 에러 처리 방법 (기본값: replace)
        """
        # TODO: 구현하세요
        pass
    
    def __iter__(self):
        """
        이터레이터 프로토콜 구현
        파일을 한 줄씩 읽어서 yield합니다.
        """
        # TODO: 구현하세요
        pass
    
    def __enter__(self):
        """컨텍스트 매니저 지원 (선택사항)"""
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """컨텍스트 매니저 지원 (선택사항)"""
        pass

