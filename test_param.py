import pytest
from bank_app import deposit

@pytest.mark.parametrize("a,b,expected",[
    (1,2,3),
    (10,10,20),
    (34,34,68)
])

def test_deposit_multiple_cases(a,b,expected):
    assert deposit(a,b) == expected