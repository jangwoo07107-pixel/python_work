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

## 실행 방법

```bash
python 00_basic/basic.py
```

Python 3 환경에서 각 파일을 단독으로 실행할 수 있습니다. (`input()`을 사용하는 파일은 실행 시 값을 입력해야 합니다.)
