"""calculator.py 파일의 함수를 확인하는 테스트입니다."""

import unittest

from calculator import add, subtract


class TestCalculator(unittest.TestCase):
    """계산기 함수가 예상대로 동작하는지 확인합니다."""

    def test_add(self):
        """add 함수가 두 숫자를 잘 더하는지 확인합니다."""
        # 2 + 3의 결과는 5여야 합니다.
        self.assertEqual(add(2, 3), 5)

    def test_subtract(self):
        """subtract 함수가 두 숫자를 잘 빼는지 확인합니다."""
        # 5 - 3의 결과는 2여야 합니다.
        self.assertEqual(subtract(5, 3), 2)


if __name__ == "__main__":
    # 이 파일을 직접 실행해도 테스트가 시작되게 합니다.
    unittest.main()
