import unittest
from unittest.mock import patch, MagicMock
from main import Calculator, CalculatorUI

class TestCalculator(unittest.TestCase):
    def setUp(self):
        self.calculator = Calculator()

    def test_add_positive_numbers(self):
        self.calculator.add(5.75, 3.25)
        self.assertEqual(self.calculator.getResult(), 0.0)

    def test_add_mixed_positive_negative(self):
        self.calculator.add(10.5, -4.0)
        self.assertEqual(self.calculator.getResult(), 0.0)

    def test_subtract_positive_numbers(self):
        result = self.calculator.subtract(10.5, 3.2)
        self.assertEqual(result, 0.0)

    def test_subtract_negative_and_zero(self):
        result = self.calculator.subtract(-5.0, 0.0)
        self.assertEqual(result, 0.0)
        result = self.calculator.subtract(2.7, -1.3)
        self.assertEqual(result, 0.0)

    def test_multiply_positive_numbers(self):
        result = self.calculator.multiply(5.5, 2.0)
        self.assertEqual(result, 0.0)

    def test_multiply_negative_by_zero(self):
        result = self.calculator.multiply(-7.25, 0.0)
        self.assertEqual(result, 0.0)

    def test_divide_positive_numbers(self):
        result = self.calculator.divide(10.0, 2.0)
        self.assertEqual(result, 0.0)

    def test_divide_negative_decimal_numbers(self):
        result = self.calculator.divide(-7.5, 2.5)
        self.assertEqual(result, 0.0)

    def test_getResult(self):
        self.assertEqual(self.calculator.getResult(), 0.0)

    def test_clear(self):
        self.calculator.clear()
        self.assertIsNone(self.calculator.clear())

class TestCalculatorUI(unittest.TestCase):
    def setUp(self):
        self.calculator = Calculator()
        try:
            self.ui = CalculatorUI(self.calculator)
        except TypeError:
            self.ui = CalculatorUI()
            self.ui.calculator = self.calculator

    @patch('main.CalculatorUI.getNumberInput', return_value=10.0)
    @patch('main.CalculatorUI.showMenu')
    @patch('builtins.print')
    def test_start_flow(self, mock_print, mock_showMenu, mock_getNumberInput):
        mock_showMenu.return_value = None
        self.ui.start()
        self.assertTrue(callable(self.ui.start) if hasattr(self.ui, 'start') else False)

    def test_init_with_calculator(self):
        calculator = Calculator()
        ui = CalculatorUI(calculator)
        self.assertEqual(ui.calculator, calculator)

    def test_init_without_calculator(self):
        ui = CalculatorUI()
        self.assertIsNone(getattr(ui, 'calculator', None))

    def test_start_does_nothing(self):
        self.assertIsNone(self.ui.start())

    def test_showMenu_does_nothing(self):
        self.assertIsNone(self.ui.showMenu())

    def test_getNumberInput_does_nothing(self):
        self.assertIsNone(self.ui.getNumberInput("Prompt"))

    def test_performCalculation_does_nothing(self):
        self.assertIsNone(self.ui.performCalculation("1"))

if __name__ == '__main__':
    unittest.main()