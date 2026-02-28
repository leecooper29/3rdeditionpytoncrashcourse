"""
Test file for Employee class showing both approaches:
1. Without fixtures (commented out)
2. With fixtures (active)
"""
import pytest
from employee import Employee


# VERSION 1: WITHOUT FIXTURES (commented out)
# def test_give_default_raise():
#     """Test that a default raise works correctly."""
#     employee = Employee('John', 'Doe', 50000)
#     employee.give_raise()
#     assert employee.annual_salary == 55000
#
#
# def test_give_custom_raise():
#     """Test that a custom raise works correctly."""
#     employee = Employee('John', 'Doe', 50000)
#     employee.give_raise(10000)
#     assert employee.annual_salary == 60000


# VERSION 2: WITH FIXTURE
@pytest.fixture
def employee():
    """An employee instance that will be available to all test functions."""
    return Employee('Madison', 'Beer', 50000)

def test_give_default_raise(employee):
    """Test that a default raise works correctly."""
    employee.give_raise()
    assert employee.annual_salary == 55000


def test_give_custom_raise(employee):
    """Test that a custom raise works correctly."""
    employee.give_raise(10000)
    assert employee.annual_salary == 60000