# python_work

파이썬 프로그래밍 학습 및 연습 예제 파일을 모아둔 저장소입니다.
주제별 학습 예제(`00`~`03`)와 연습 문제(`99_exam`)로 구성되어 있습니다.

## 폴더 구조

```
python_work/
├── 00_basic/          # 파이썬 기초
├── 01_string/         # 문자열
├── 02_statement/      # 제어문 (조건문, 반복문)
├── 03_datastructure/  # 자료구조
└── 99_exam/           # 연습 문제
    ├── basic/
    ├── datastructure/
    └── statement/
```

## 학습 내용

### 00_basic — 파이썬 기초
| 파일 | 내용 |
|------|------|
| `basic.py` | 기본 출력, 산술 연산(`+ / % //`) |
| `datatype.py` | 데이터 타입 확인(`type()`), 타입 오류 예제 |
| `print.py` | `%d`, `%f`, `%s` 등 포맷 문자를 이용한 출력 |
| `format_fstring.py` | `format()` 메서드와 f-string 출력 포맷팅 |
| `in_out.py` | 표준 입력(`input`)과 출력, 형변환 |
| `opr_test.py` | 산술 · 비교 연산자 |
| `module_test.py` | 모듈 사용(`import`, `random` 등) |

### 01_string — 문자열
| 파일 | 내용 |
|------|------|
| `string_test.py` | 문자열 작성 방법(`''`, `""`, `'''`, `"""`) |
| `string_method_test.py` | `upper`, `lower`, `swapcase`, `title`, `replace` 등 |
| `string_search_test.py` | `count`, `find`, `rfind`, `index` 검색 함수 |
| `string_slicing_test.py` | 문자열 인덱싱과 슬라이싱 |
| `string_is_type_test.py` | `isdigit` 등 `isXXXX` 타입 체크 함수 |

### 02_statement — 제어문
| 파일 | 내용 |
|------|------|
| `if_test1.py` | `if` / `if ~ else` 조건문 |
| `elif_test.py` | `elif` 다중 조건문 (나이별 요금 예제) |
| `for_test1.py` | `for` 반복문, `range()` |

### 03_datastructure — 자료구조
| 파일 | 내용 |
|------|------|
| `list_test1.py` | 리스트 기본(생성, 다양한 타입 저장) |
| `list_test2.py` | `list()`와 `[]`로 리스트 생성, `len()` |

## 연습 문제 (99_exam)

### basic
| 파일 | 문제 |
|------|------|
| `basic_exam1.py` | 국어·영어·수학 점수의 총점과 평균 출력 |
| `basic_exam2.py` | 위 문제를 `input`으로 점수를 입력받아 처리 |
| `basic_exam3.py` | 총점·평균을 `%` 포맷, `format()`, f-string 3가지 방식으로 출력 |

### datastructure
| 파일 | 문제 |
|------|------|
| `list_exam1.py` | 리스트에 점수를 저장하고 총합과 평균 계산 |
| `list_exam2.py` | `python programming` 문자열을 `for`문으로 정방향·역방향 출력 (문자열/리스트 변환) |
| `python기본예제.pdf` | 파이썬 기본 예제 문제 자료 |

### statement
| 파일 | 문제 |
|------|------|
| `if_exam1.py` | 숫자 입력 후 짝수/홀수 판별, 출력 방식 비교 |
| `if_exam2.py` | 두 사람의 주사위 대결 (`random`) |
| `if_exam3.py` | 점수에 따른 학점(A~F) 판정 |
| `if_exam4.py` | 중첩 `if`로 합격 / 재시험 판정 |
| `for_exam1.py` | 입력받은 단의 구구단 출력 |
| `for_exam2.py` | 문자열 함수로 A~Z 출력 |
| `multi_for_exam.py` | 중첩 `for`로 전체 구구단 출력 |
| `multi_for_exam2.py` | 중첩 `for`를 이용한 문자 패턴 출력 |

## 다른 PC에서 처음 받기 (GitHub → 로컬)

다른 데스크탑에서 GitHub에 올라간 내용을 **처음** 내려받을 때의 순서입니다.

### 1. Git 설치 확인
```bash
git --version
```
설치되어 있지 않다면 https://git-scm.com 에서 설치합니다.

### 2. 작업할 폴더로 이동
```bash
cd C:\00_aix_21\work
```
(원하는 위치로 이동하면 됩니다.)

### 3. 저장소 복제 (clone)
```bash
git clone https://github.com/jangwoo07107-pixel/python_work.git
```
`python_work` 폴더가 생성되며 전체 내용과 커밋 이력이 내려받아집니다.

### 4. 폴더 이동 및 확인
```bash
cd python_work
git status
git log --oneline
```

### 5. 사용자 정보 설정 (처음 한 번만)
커밋을 하려면 이름과 이메일 설정이 필요합니다.
```bash
git config --global user.name "이름"
git config --global user.email "이메일"
```

### 6. 이후 작업 흐름
| 상황 | 명령어 |
|------|--------|
| 작업 시작 전 최신 내용 받기 | `git pull` |
| 변경 파일 확인 | `git status` |
| 변경 파일 스테이징 | `git add .` |
| 커밋 | `git commit -m "메시지"` |
| GitHub에 올리기 | `git push` |

> 💡 여러 PC에서 작업할 때는 **작업 시작 전 `git pull`**, **작업 종료 후 `git push`** 를 습관화하면 충돌을 줄일 수 있습니다.
> push 시 GitHub 로그인(브라우저 인증 또는 토큰)을 요구할 수 있습니다.

## 파일 수정 후 GitHub에 올리기 (로컬 → GitHub)

폴더의 파일을 수정한 시점부터 GitHub에 올리기까지의 순서입니다.

### 1. 변경 내용 확인
```bash
git status    # 수정된 파일, 새 파일 목록 확인
git diff      # (선택) 변경 내용 상세 확인
```

### 2. 스테이징 (커밋할 파일 선택)
```bash
git add .               # 변경된 모든 파일
git add README.md       # 특정 파일만
```

### 3. 커밋 (변경 내용 기록)
```bash
git commit -m "변경 내용을 설명하는 메시지"
```

### 4. GitHub에 올리기
```bash
git push
```

### 요약
```
git status → git add . → git commit -m "메시지" → git push
```

### 참고
- 다른 PC에서도 작업했다면 시작 전에 `git pull`로 최신 내용을 먼저 받습니다.
- push가 `rejected`로 거부되면 `git pull`로 원격 변경을 합친 뒤 다시 `git push` 합니다.
- GitHub 로그인(브라우저 인증 또는 토큰)을 요구하면 한 번 인증하면 됩니다.

## 실행 방법

```bash
python 00_basic/basic.py
```

Python 3 환경에서 각 파일을 단독으로 실행할 수 있습니다. (`input()`을 사용하는 파일은 실행 시 값을 입력해야 합니다.)
