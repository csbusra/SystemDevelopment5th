"""
Test suite for the Calculator class.
"""

import pytest
from calculator.calculator import Calculator, InvalidInputException


class TestAddition:
    """Tests for the add method."""

    def test_add_positive_numbers(self):
        """Test adding two positive numbers."""
        # Arrange
        calc = Calculator()
        a = 5
        b = 3
        expected = 8

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_negative_numbers(self):
        """Test adding two negative numbers."""
        # Arrange
        calc = Calculator()
        a = -5
        b = -3
        expected = -8

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_positive_and_negative(self):
        """Test adding positive and negative numbers."""
        # Arrange
        calc = Calculator()
        a = 5
        b = -3
        expected = 2

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_negative_and_positive(self):
        """Test adding negative and positive numbers."""
        # Arrange
        calc = Calculator()
        a = -5
        b = 3
        expected = -2

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_positive_with_zero(self):
        """Test adding positive number with zero."""
        # Arrange
        calc = Calculator()
        a = 5
        b = 0
        expected = 5

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_zero_with_positive(self):
        """Test adding zero with positive number."""
        # Arrange
        calc = Calculator()
        a = 0
        b = 5
        expected = 5

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_floats(self):
        """Test adding floating point numbers."""
        # Arrange
        calc = Calculator()
        a = 2.5
        b = 3.7
        expected = 6.2

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == pytest.approx(expected)



class TestSubtraction:
    """Tests for the subtract method."""

    def test_subtract_positive_numbers(self):
        calc = Calculator()
        assert calc.subtract(5, 3) == 2

    def test_subtract_negative_numbers(self):
        calc = Calculator()
        assert calc.subtract(-5, -3) == -2

    def test_subtract_positive_and_negative(self):
        calc = Calculator()
        assert calc.subtract(5, -3) == 8

    def test_subtract_negative_and_positive(self):
        calc = Calculator()
        assert calc.subtract(-5, 3) == -8

    def test_subtract_zero(self):
        calc = Calculator()
        assert calc.subtract(5, 0) == 5

    def test_subtract_equal_numbers(self):
        calc = Calculator()
        assert calc.subtract(5, 5) == 0

    def test_subtract_floats(self):
        calc = Calculator()
        assert calc.subtract(5.5, 2.2) == pytest.approx(3.3)




class TestMultiplication:
    """Tests for the multiply method."""

    def test_multiply_positive_numbers(self):
        calc = Calculator()
        assert calc.multiply(5, 3) == 15

    def test_multiply_negative_numbers(self):
        calc = Calculator()
        assert calc.multiply(-5, -3) == 15

    def test_multiply_positive_and_negative(self):
        calc = Calculator()
        assert calc.multiply(5, -3) == -15

    def test_multiply_negative_and_positive(self):
        calc = Calculator()
        assert calc.multiply(-5, 3) == -15

    def test_multiply_by_zero(self):
        calc = Calculator()
        assert calc.multiply(5, 0) == 0

    def test_multiply_by_one(self):
        calc = Calculator()
        assert calc.multiply(5, 1) == 5

    def test_multiply_floats(self):
        calc = Calculator()
        assert calc.multiply(2.5, 2.0) == pytest.approx(5.0)




class TestDivision:
    """Tests for the divide method."""

    def test_divide_positive_numbers(self):
        calc = Calculator()
        assert calc.divide(6, 3) == 2

    def test_divide_negative_numbers(self):
        calc = Calculator()
        assert calc.divide(-6, -3) == 2

    def test_divide_positive_and_negative(self):
        calc = Calculator()
        assert calc.divide(6, -3) == -2

    def test_divide_negative_and_positive(self):
        calc = Calculator()
        assert calc.divide(-6, 3) == -2

    def test_divide_zero_numerator(self):
        calc = Calculator()
        assert calc.divide(0, 5) == 0

    def test_divide_floats(self):
        calc = Calculator()
        assert calc.divide(7.5, 2.5) == pytest.approx(3.0)

    def test_divide_by_zero(self):
        calc = Calculator()
        with pytest.raises(ValueError) as exc_info:
            calc.divide(10, 0)

        assert str(exc_info.value) == "Cannot divide by zero"


class TestInputValidation:
    """Tests for input range validation."""

    def test_invalid_input_exception_message(self):
        calc = Calculator()
        with pytest.raises(InvalidInputException) as exc_info:
            calc.add(1000001, 1)

        assert str(exc_info.value) == "Input value is outside the acceptable range."

    def test_add_above_maximum(self):
        calc = Calculator()
        with pytest.raises(InvalidInputException):
            calc.add(1000001, 1)

    def test_add_below_minimum(self):
        calc = Calculator()
        with pytest.raises(InvalidInputException):
            calc.add(-1000001, 1)

    def test_add_at_maximum_boundary(self):
        calc = Calculator()
        assert calc.add(1000000, 0) == 1000000

    def test_add_at_minimum_boundary(self):
        calc = Calculator()
        assert calc.add(-1000000, 0) == -1000000

    def test_subtract_invalid_input(self):
        calc = Calculator()
        with pytest.raises(InvalidInputException):
            calc.subtract(1000001, 5)

    def test_subtract_invalid_second_input(self):
        calc = Calculator()
        with pytest.raises(InvalidInputException):
            calc.subtract(5, 1000001)

    def test_multiply_invalid_input(self):
        calc = Calculator()
        with pytest.raises(InvalidInputException):
            calc.multiply(-1000001, 5)

    def test_multiply_invalid_second_input(self):
        calc = Calculator()
        with pytest.raises(InvalidInputException):
            calc.multiply(5, -1000001)

    def test_divide_invalid_input(self):
        calc = Calculator()
        with pytest.raises(InvalidInputException):
            calc.divide(1000001, 5)

    def test_divide_invalid_second_input(self):
        calc = Calculator()
        with pytest.raises(InvalidInputException):
            calc.divide(5, -1000001)

    def test_add_invalid_second_input(self):
        calc = Calculator()
        with pytest.raises(InvalidInputException):
            calc.add(5, -1000001)



