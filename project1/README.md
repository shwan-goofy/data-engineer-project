# 🚀 The Log Master: 대용량 로그 분석 파이프라인

주니어 데이터 엔지니어를 위한 파이썬 Deep Dive 실전 과제입니다.

## 📋 목차

- [과제 개요](#과제-개요)
- [시나리오](#시나리오)
- [환경 설정](#환경-설정)
- [단계별 요구사항](#단계별-요구사항)
- [실행 방법](#실행-방법)
- [평가 기준](#평가-기준)
- [Bonus 과제](#bonus-과제)

---

## 과제 개요

이 과제는 다음 파이썬 핵심 개념들을 실전에서 활용하도록 설계되었습니다:

- **Data Model**: 매직 메서드(`__len__`, `__getitem__`, `__iter__`)를 활용한 파이써닉한 객체 설계
- **Sequence**: 제너레이터를 활용한 메모리 효율적인 데이터 처리
- **Text & Bytes**: 인코딩 에러 처리 및 유니코드 샌드위치 원칙
- **Dict & Set**: Counter, defaultdict, set을 활용한 고성능 집계
- **Functional Programming**: 순수 함수와 부작용 분리

---

## 시나리오

당신은 **e-커머스 회사의 주니어 데이터 엔지니어**입니다. 

레거시 웹 서버에서 생성된 로그 파일들이 매일 수 GB씩 쌓이고 있습니다. 이 로그 파일들은 인코딩이 엉망이고(일부는 깨져 있음), 포맷도 비정형입니다. 

분석팀이 이 데이터를 사용할 수 있도록 **"읽기 → 정제(Parsing) → 집계(Aggregation) → 적재"** 하는 파이프라인을 객체지향 및 함수형 프로그래밍 기법을 섞어 구현해야 합니다.

### 로그 포맷 예시

```text
[INFO] 2024-01-15 10:00:01 | User:A101 | Path:/product/shoes | 200
[WARN] 2024-01-15 10:00:05 | User:B202 | Path:/cart | 404
[ERROR] 2024-01-15 10:00:10 | User:C303 | Msg:Connection Refused by DB | 500
�� (깨진 문자열, 인코딩 에러 유발용)
[INFO] 2024-01-15 10:00:12 | User:A101 | Path:/checkout | 200
```

---

## 환경 설정

### 1. 필수 요구사항

- Docker & Docker Compose 설치
- Python 3.11 이상
- Git

### 2. 프로젝트 구조

```
project1/
├── docker/
│   ├── log-generator/
│   │   ├── Dockerfile
│   │   └── generate_logs.py
│   └── docker-compose.yml
├── src/
│   ├── __init__.py
│   ├── main.py          # 메인 파이프라인 (스켈레톤 제공)
│   ├── loader.py        # TODO: Step 1 구현
│   ├── models.py        # TODO: Step 2 구현
│   ├── transformers.py  # TODO: Step 3 구현
│   └── analyzers.py     # TODO: Step 4 구현
├── logs/                # Docker 컨테이너가 로그를 생성하는 디렉토리
├── .gitignore
├── requirements.txt
└── README.md
```

### 3. 로그 생성 컨테이너 실행

```bash
# 프로젝트 디렉토리로 이동
cd project1

# Docker 컨테이너 실행
cd docker
docker-compose up -d

# 로그 생성 확인
tail -f ../logs/access.log

# 컨테이너 상태 확인
docker-compose ps

# 컨테이너 중지
docker-compose down
```

### 4. Python 환경 설정

```bash
# 가상환경 생성 (권장)
python -m venv venv

# 가상환경 활성화
source venv/bin/activate  # macOS/Linux
# 또는
venv\Scripts\activate     # Windows

# 의존성 설치 (표준 라이브러리만 사용하므로 비어있을 수 있음)
pip install -r requirements.txt
```

---

## 단계별 요구사항

### Step 1: 데이터 수집기 구현 (`loader.py`)

**목표**: 메모리를 효율적으로 사용하며 인코딩 문제를 방어합니다.

**요구사항**:

1. `FileLoader` 클래스나 제너레이터 함수를 만드세요.
2. 파일을 한 번에 읽지 말고(`read()` ❌), **제너레이터(`yield`)** 를 사용하여 한 줄씩 반환해야 합니다.
3. 파일을 읽을 때 `utf-8`로 디코딩하되, **깨진 문자가 있어도 파이프라인이 멈추지 않도록** `errors` 파라미터를 적절히 처리하세요.
4. **유니코드 샌드위치** 원칙을 지켜, 입력 시점에 바로 `str`로 변환하여 내보내세요.

**핵심 개념**:
- Generator (메모리 효율)
- Encoding/Decoding (유니코드 샌드위치)
- Error Handling

---

### Step 2: 데이터 파싱 및 모델링 (`models.py`)

**목표**: 파이썬다운 객체 설계 및 매직 메서드 활용.

**요구사항**:

1. 로그 한 줄을 담을 `LogEntry` 객체를 정의하세요. (`namedtuple` 혹은 `dataclass` 권장)
   - 필드: `level`, `timestamp`, `user_id`, `path`, `message`, `status`

2. `LogDataset` 클래스를 만드세요:
   - 내부에 파싱된 `LogEntry` 리스트를 가집니다.
   - `__len__`: 전체 로그 개수 반환
   - `__getitem__`: 인덱싱 및 슬라이싱 지원
   - `__iter__`: for 문에서 순회 가능해야 함

3. (선택) `__add__`를 구현하여 두 개의 `LogDataset`을 합칠 수 있게 만드세요.

**핵심 개념**:
- Data Model (Magic Methods)
- Sequence Protocol
- Immutable Data Structures

---

### Step 3: 데이터 정제 및 변환 (`transformers.py`)

**목표**: 계산(순수 함수)과 액션(부작용)의 분리.

**요구사항**:

1. **순수 함수**로만 구성된 변환 모듈을 만드세요:
   - `parse_line(line: str) -> LogEntry`: 문자열을 객체로 변환
   - `filter_error(entry: LogEntry) -> bool`: 상태 코드가 500 이상인 것만 필터링
   - `mask_user_id(entry: LogEntry) -> LogEntry`: 개인정보 보호를 위해 User ID 일부 마스킹

2. 위 함수들을 `map`, `filter` 혹은 리스트 컴프리헨션을 사용하여 데이터에 적용하세요.

3. `functools.partial`을 사용하여 `parse_line` 함수의 구분자(delimiter) 설정을 고정하여 재사용성을 높여보세요.

**핵심 개념**:
- Pure Functions (순수 함수)
- Functional Programming
- Regular Expressions

---

### Step 4: 집계 및 분석 (`analyzers.py`)

**목표**: 고성능 자료구조 활용.

**요구사항**:

1. `collections.Counter`를 사용하여:
   - **시간대별(시간 단위) 요청 수** 계산
   - **상태 코드(200, 404, 500) 빈도** 계산

2. `set`을 사용하여:
   - **중복 없는 유니크 사용자 ID(UV)** 목록 추출

3. `defaultdict`를 사용하여:
   - `Path`별로 접근한 User ID 리스트를 그룹핑
   - 예: `{"/product/shoes": ["A101", "C303"], ...}`

**핵심 개념**:
- Counter, defaultdict, set
- Data Aggregation
- Performance Optimization

---

## 실행 방법

### 1. 로그 생성 시작

```bash
cd docker
docker-compose up -d
cd ..
```

### 2. 구현 진행

`src/` 디렉토리의 각 모듈을 순서대로 구현합니다:
1. `loader.py`
2. `models.py`
3. `transformers.py`
4. `analyzers.py`
5. `main.py` (TODO 부분 연결)

### 3. 프로그램 실행

```bash
python src/main.py
```

### 4. 예상 출력

```
============================================================
The Log Master Pipeline Started...
============================================================
[INFO] 로그 파일: /path/to/logs/access.log
[INFO] 파일 크기: 1234.56 KB

[Step 1] 로그 파일 로딩 중...
[Step 2] 로그 파싱 및 데이터셋 구축 중...
[Step 3] 데이터 정제 중...
[Step 4] 데이터 분석 및 집계 중...

============================================================
분석 결과
============================================================
✅ 총 로그 개수: 10,523
✅ 유니크 사용자 수: 12
✅ 에러 로그 수: 1,052

📊 시간대별 요청 수:
  09시: 1,250
  10시: 1,520
  11시: 1,430
  ...

📊 상태 코드 분포:
  200: 7,366 (70%)
  404: 2,105 (20%)
  500: 1,052 (10%)

📊 가장 많이 접근한 경로:
  1. /product/shoes: 850
  2. /cart: 720
  3. /checkout: 650
  ...

============================================================
파이프라인 완료!
============================================================
```

---

## 평가 기준

### 1. Pythonic Code (30점)

- ✅ Java처럼 `get_length()` 메서드를 만들었는가, 아니면 `__len__`을 구현하여 `len()`을 썼는가?
- ✅ 반복문(`for i in range(len(data))`) 대신 `for item in data` 혹은 `enumerate`를 썼는가?
- ✅ `if key in dict` 체크 대신 `defaultdict`나 `Counter`를 활용했는가?
- ✅ List comprehension, generator expression을 적절히 사용했는가?

### 2. Memory Efficiency (25점)

- ✅ 파일을 `readlines()`로 통째로 메모리에 올리지 않고 제너레이터(`yield`)를 사용했는가?
- ✅ 대용량 처리를 가정하고 `list` 대신 `iterator` 흐름을 유지했는가?
- ✅ 불필요한 데이터 복사를 피했는가?

### 3. Robustness (25점)

- ✅ 인코딩 에러(`UnicodeDecodeError`) 발생 시 프로그램이 죽는가, 로그를 남기고 넘어가는가?
- ✅ 파싱 불가능한 로그 라인이 들어왔을 때 예외 처리가 되어 있는가?
- ✅ Edge case(빈 파일, 빈 줄, 깨진 포맷)를 처리했는가?

### 4. Separation of Concerns (20점)

- ✅ 비즈니스 로직(데이터 변환)과 I/O 로직(파일 읽기/쓰기)이 섞여 있는가, 분리되어 있는가?
- ✅ 순수 함수와 부작용 있는 함수를 명확히 구분했는가?
- ✅ 각 모듈이 단일 책임을 가지고 있는가?

---

## Bonus 과제

### 심화 1: "나만의 DataFrame" (30점)

**Step 2의 `LogDataset`** 을 확장하여 다음 기능을 추가하세요:

```python
# Pandas 스타일의 Boolean Masking
errors = dataset[dataset['status'] >= 500]
info_logs = dataset[dataset['level'] == 'INFO']

# 체이닝
result = dataset.filter(lambda e: e.status >= 400).map(mask_user_id)
```

이 과정에서 `__getitem__` 내부 로직을 얼마나 유연하게 처리하는지 확인할 수 있습니다.

### 심화 2: 성능 측정 및 최적화 (20점)

1. `time` 모듈을 사용하여 각 단계의 실행 시간을 측정하세요.
2. 병목 구간을 찾아 최적화하세요.
3. 10만 줄 이상의 로그를 1초 이내에 처리할 수 있도록 개선하세요.

### 심화 3: 테스트 코드 작성 (20점)

1. `pytest`를 사용하여 각 모듈의 단위 테스트 작성
2. Edge case를 포함한 테스트 케이스 작성
3. 테스트 커버리지 80% 이상 달성

---

## 힌트

<details>
<summary>Step 1: 제너레이터 사용법</summary>

```python
def load_logs(filepath):
    with open(filepath, 'r', encoding='utf-8', errors='replace') as f:
        for line in f:
            line = line.strip()
            if line:  # 빈 줄 제외
                yield line
```
</details>

<details>
<summary>Step 2: NamedTuple 사용법</summary>

```python
from typing import NamedTuple, Optional

class LogEntry(NamedTuple):
    level: str
    timestamp: str
    user_id: str
    path: Optional[str]
    message: Optional[str]
    status: int
```
</details>

<details>
<summary>Step 3: 정규식 패턴</summary>

```python
import re

# INFO/WARN 패턴
pattern = r'\[(\w+)\]\s+([\d\-:\s]+)\s+\|\s+User:(\w+)\s+\|\s+Path:([^\|]+)\s+\|\s+(\d+)'
match = re.match(pattern, line)
if match:
    level, timestamp, user_id, path, status = match.groups()
```
</details>

<details>
<summary>Step 4: Counter 사용법</summary>

```python
from collections import Counter

# 상태 코드 카운팅
status_codes = [entry.status for entry in dataset]
status_distribution = Counter(status_codes)

print(status_distribution.most_common(5))
# [(200, 7366), (404, 2105), (500, 1052), ...]
```
</details>

---

## FAQ

### Q1: Docker 컨테이너가 시작되지 않아요.

```bash
# 로그 확인
docker-compose logs -f log-generator

# 권한 문제 시
chmod +x docker/log-generator/generate_logs.py
```

### Q2: 로그 파일이 너무 커져요.

```bash
# 컨테이너 재시작 (로그 초기화)
docker-compose down
rm logs/access.log
docker-compose up -d
```

### Q3: 파이썬 경로 문제가 발생해요.

```bash
# 프로젝트 루트에서 실행
python src/main.py

# 또는 PYTHONPATH 설정
export PYTHONPATH="${PYTHONPATH}:$(pwd)"
python src/main.py
```

---

## 제출 방법

1. Git repository에 코드를 push하세요.
2. README에 다음 내용을 추가하세요:
   - 구현 완료한 기능
   - 실행 스크린샷
   - 겪었던 어려움과 해결 방법

---

## 참고 자료

- [Python Data Model](https://docs.python.org/3/reference/datamodel.html)
- [Python Generators](https://wiki.python.org/moin/Generators)
- [Unicode HOWTO](https://docs.python.org/3/howto/unicode.html)
- [collections 모듈](https://docs.python.org/3/library/collections.html)
- [functools 모듈](https://docs.python.org/3/library/functools.html)

