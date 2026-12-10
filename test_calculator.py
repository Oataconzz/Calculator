from calculator import add, subtract, multiply, divide,CircleArea
from batch_calculator import process_calculation
def test_add():
    assert add(2, 3) == 5
def test_subtract():
    assert subtract(6, 2) == 4
def test_divide():
    assert divide(6, 2) == 3
def test_multiply():
    assert multiply(6, 2) == 12
def test_divide_uneven():
    assert divide(5,2) == 2.5
def test_circleArea():
    assert CircleArea(-4) == "Error"
def test_process_add():
    assert process_calculation("add", "2", "3") == ("OK", 5.0, "")
def test_process_subtract():
    assert process_calculation("subtract", "6", "2") == ("OK", 4.0, "")
def test_process_multiply():
    assert process_calculation("multiply", "6", "2") == ("OK", 12.0, "")
def test_process_divide():
    assert process_calculation("divide", "6", "2") == ("OK", 3.0, "")
def test_process_divide_uneven():
    assert process_calculation("divide", "5", "2") == ("OK", 2.5, "")
def test_process_divide_by_zero():
    assert process_calculation("divide", "5", "0") == ("ERROR", "", "DIVISION_BY_ZERO")
def test_process_unknown_operation():
    assert process_calculation("unknown_op", "5", "2") == ("ERROR", "", "UNKNOWN_OPERATION")
def test_process_invalid_number():
    assert process_calculation("add", "five", "2") == ("ERROR", "", "INVALID_NUMBER")
def test_process_whitespace():
    assert process_calculation(" add ", " 2 ", " 3 ") == ("OK", 5.0, "")