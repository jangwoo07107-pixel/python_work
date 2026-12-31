# python_work

파이썬 프로그래밍 학습 및 연습 예제 파일을 모아둔 저장소입니다.
주제별 학습 예제(`00`~`04`)와 연습 문제(`99_exam`)로 구성되어 있습니다.

## 폴더 구조

```
python_work/
├── 00_basic/          # 파이썬 기초
├── 01_string/         # 문자열
├── 02_statement/      # 제어문 (조건문, 반복문)
├── 03_datastructure/  # 자료구조
├── 04_function/       # 함수
└── 99_exam/           # 연습 문제
    ├── basic/
    ├── datastructure/
    ├── function/
    ├── statement/
    └── review/        # 복습용 예제와 연습문제 (answer/ 에 정답)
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
| `list_test2.py` | `list()`와 `[]`로 리스트 생성, `len()`, `range()`/문자열을 리스트로 변환, 인덱스(양수/음수) |
| `list_test3.py` | 리스트 메서드: `append`, `insert`, `remove`, `pop`, `sort`, `reverse`, `reversed()` |
| `list_slicing_test.py` | 리스트 슬라이싱 `[시작:끝:간격]` |
| `list_func_test1.py` | 집계 함수 `len`, `sum`, `max`, `min`, `in` / `not in` 연산자 |

### 04_function — 함수
| 파일 | 내용 |
|------|------|
| `function_test.py` | 함수 정의와 호출, `return`, 매개변수, 기본값 매개변수, 가변 매개변수(`*values`) |
| `function_test2.py` | 기본값 매개변수와 키워드 인자(`mark='!'`) 호출 |

## 연습 문제 (99_exam)

### basic
| 파일 | 문제 |
|------|------|
| `basic_exam1.py` | 국어·영어·수학 점수의 총점과 평균 출력 |
| `basic_exam2.py` | 위 문제를 `input`으로 점수를 입력받아 처리 |
| `basic_exam3.py` | 총점·평균을 `%` 포맷, `format()`, f-string 3가지 방식으로 출력 |
| `basic_exam4_1.py` | 함수로 만든 미니 계산기 (더하기·곱하기·빼기·나누기, `split()` 입력) |
| `basic_exam4_2.py` | 용도(가정용·상업용·공업용)별 수도 요금과 부가세 계산 |
| `basic_exam4_3.py` | 함수로 총합, 홀수의 합, 짝수의 합 구하기 |
| `basic_exam4_4.py` | 정수를 입력받아 구구단 출력 (작성 중) |

### datastructure
| 파일 | 문제 |
|------|------|
| `list_exam1.py` | 리스트에 점수를 저장하고 총합과 평균 계산 |
| `list_exam2.py` | `python programming` 문자열을 `for`문으로 정방향·역방향 출력 (문자열/리스트 변환) |
| `list_exam3.py` | 요소 개수와 값을 입력받아 리스트 작성, 정방향·역방향 출력, 합계·평균 |
| `list_exam3_1.py` | 위 문제를 `append`와 `isdigit()`으로 숫자/문자 구분해 처리 |
| `list_exam4.py` | 학생 리스트 만들기: `extend`, 요소 변경(`index`), 슬라이싱, `sort`, `insert`, 리스트 안의 리스트(중첩 리스트) |
| `python기본예제.pdf` | 파이썬 기본 예제 문제 자료 |

### function
| 파일 | 문제 |
|------|------|
| `function_exam1.py` | 짝수 판별, 양수의 합, 학점 판정 함수와 주급 계산 (딕셔너리 사용) |
| `function_exam2.py` | 함수를 나눠 만든 주사위 대결 (딕셔너리로 값 공유) |
| `function_exam3.py` | `function_exam2.py` 발전판: 주사위 베팅 게임 (함수 분리, 반환값, 라운드 기록) |
| `function_exam4.py` | 도형(사각형·원·삼각형) 면적 구하기 메뉴 (처음 작성한 코드, 수정 전) |
| `function_exam4_1.py` | 위 문제를 `return`하는 함수와 재귀 호출로 정리 (`while` 사용 예시는 주석 참고) |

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

### review — 복습용 예제 (집에서 혼자 복습)
문제 파일은 `# 여기에 작성` 부분에 직접 코드를 쓰고, 막히면 `answer/` 의 같은 이름 파일을 참고합니다.

| 파일 | 내용 |
|------|------|
| `review1_basic.py` | 기초: 출력 포맷, 연산자, `input`, 변수 교환 |
| `review2_string.py` | 문자열 메서드, 검색, 슬라이싱 |
| `review3_if.py` | `if` / `elif` / `else`, 윤년 판별 등 |
| `review4_for.py` | `for`, `range`, 중첩 `for`, 구구단 · 별 찍기 |
| `review5_list.py` | 리스트 기초: 인덱스, `len`, `for`, 집계 |
| `review6_list_study.py` | **학습용**: 실행하며 "예상 결과"와 비교해 이해하는 리스트 메서드·슬라이싱·집계 예제 |
| `review7_list_practice.py` | 리스트 메서드·슬라이싱·집계 응용 연습문제 |
| `answer/` | 위 문제들의 정답 (`review6` 은 학습용이라 정답 없음) |

**추천 복습 순서**: `03_datastructure` 의 수업 파일 읽기 → `review6_list_study.py` 실행해 보기 → `review7_list_practice.py` 풀기 → `answer/` 로 확인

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

Python 3 환경에서(`function_exam1.py`, `function_exam2.py`는 f-string 안에 같은 따옴표를 사용하므로 3.12 이상 필요) 각 파일을 단독으로 실행할 수 있습니다. (`input()`을 사용하는 파일은 실행 시 값을 입력해야 합니다.)
