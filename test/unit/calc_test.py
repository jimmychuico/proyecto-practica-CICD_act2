import unittest
from unittest.mock import patch
import pytest

from app.calc import Calculator


def mocked_validation(*args, **kwargs):
    return True


@pytest.mark.unit
class TestCalculate(unittest.TestCase):
    def setUp(self):
        self.calc = Calculator()

    def test_add_method_returns_correct_result(self):
        self.assertEqual(4, self.calc.add(2, 2))
        self.assertEqual(0, self.calc.add(2, -2))
        self.assertEqual(0, self.calc.add(-2, 2))
        self.assertEqual(1, self.calc.add(1, 0))

    def test_divide_method_returns_correct_result(self):
        self.assertEqual(1, self.calc.divide(2, 2))
        self.assertEqual(1.5, self.calc.divide(3, 2))

    def test_add_method_fails_with_nan_parameter(self):
        self.assertRaises(TypeError, self.calc.add, "2", 2)
        self.assertRaises(TypeError, self.calc.add, 2, "2")
        self.assertRaises(TypeError, self.calc.add, "2", "2")
        self.assertRaises(TypeError, self.calc.add, None, 2)
        self.assertRaises(TypeError, self.calc.add, 2, None)
        self.assertRaises(TypeError, self.calc.add, object(), 2)
        self.assertRaises(TypeError, self.calc.add, 2, object())

    def test_divide_method_fails_with_nan_parameter(self):
        self.assertRaises(TypeError, self.calc.divide, "2", 2)
        self.assertRaises(TypeError, self.calc.divide, 2, "2")
        self.assertRaises(TypeError, self.calc.divide, "2", "2")

    def test_divide_method_fails_with_division_by_zero(self):
        self.assertRaises(TypeError, self.calc.divide, 2, 0)
        self.assertRaises(TypeError, self.calc.divide, 2, -0)
        self.assertRaises(TypeError, self.calc.divide, 0, 0)
        self.assertRaises(TypeError, self.calc.divide, "0", 0)

    @patch('app.util.validate_permissions', side_effect=mocked_validation, create=True)
    def test_multiply_method_returns_correct_result(self, _validate_permissions):
        self.assertEqual(4, self.calc.multiply(2, 2))
        self.assertEqual(0, self.calc.multiply(1, 0))
        self.assertEqual(0, self.calc.multiply(-1, 0))
        self.assertEqual(-2, self.calc.multiply(-1, 2))

    # --- NUEVAS PRUEBAS PARA SQRT Y LOG10 ---

    #  cassos de raiz validos
    def test_sqrt_success(self):
        calc = Calculator()
        assert calc.sqrt(16) == 4
        assert calc.sqrt(0) == 0

    #  cassos de raiz con negativos- error
    def test_sqrt_negative_number(self):
        calc = Calculator()
        with pytest.raises(TypeError):
            calc.sqrt(-1)

    #  cassos de raiz con error
    def test_sqrt_invalid_type(self):
        calc = Calculator()
        with pytest.raises(TypeError):
            calc.sqrt("hola")  # no se permite string


    def test_log10_success(self):
        calc = Calculator()
        assert calc.log10(10) == 1
        assert calc.log10(100) == 2

    def test_power_success(self):
        calc = Calculator()
        assert calc.power(2, 3) == 8
        assert calc.power(5, 0) == 1
    
    def test_power_invalid_type(self):
        calc = Calculator()
        with pytest.raises(TypeError):
            calc.power("a", 2)


    def test_log10_invalid_type(self):
        calc = Calculator()
        with pytest.raises(TypeError):
            calc.log10("texto")  # no se permite string


    def test_log10_zero_or_negative(self):
        calc = Calculator()
        with pytest.raises(TypeError):
            calc.log10(0)

        with pytest.raises(TypeError):
            calc.log10(-5)


if __name__ == "__main__":  # pragma: no cover
    unittest.main()
# funcion para probar metodos estaticos.        
def test_is_number():
    assert Calculator.is_number(5)
    assert Calculator.is_number(3.14)
    assert not Calculator.is_number("hello")
    assert not Calculator.is_number(None)
    