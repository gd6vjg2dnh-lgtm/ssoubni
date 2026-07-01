# Git 실습용 Python 계산기

아주 작은 Python 프로젝트입니다.
Git에서 파일 추가, 변경 확인, 테스트 실행을 연습할 때 사용합니다.

## 파일 설명

- `calculator.py`: 더하기 함수를 담은 파일입니다.
- `test_calculator.py`: 더하기 함수가 잘 동작하는지 확인하는 테스트 파일입니다.

## 실행 방법

아래 명령으로 테스트를 실행할 수 있습니다.

```powershell
python -m unittest
```

## 함수 설명

`add(a, b)` 함수는 숫자 2개를 받아서 더한 값을 돌려줍니다.

예시:

```python
from calculator import add

result = add(2, 3)
print(result)  # 5
```

## 빼기 함수 예시

`subtract(a, b)` 함수는 첫 번째 숫자에서 두 번째 숫자를 뺀 값을 돌려줍니다.

예시:

```python
from calculator import subtract

result = subtract(5, 3)
print(result)  # 2
```

## 테스트 실행 방법

코드를 바꾼 뒤에는 아래 명령으로 테스트를 실행합니다.

```powershell
python -m unittest
```
