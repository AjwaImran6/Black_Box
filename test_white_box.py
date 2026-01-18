import pytest
from bank_app import deposit, withdraw,transfer,calculate_interest,check_loan_eligibility

def test_valid_deposit():
    assert deposit(100,100) == 200

def test_invalid_deposit():
    with pytest.raises(ValueError):
        deposit(100,0)

def test_valid_withdraw():
    assert withdraw(100,100) == 0

def test_with_invalid_balance():
    with pytest.raises(ValueError):
        withdraw(100,200)
def test_with_invalid_amount():
    with pytest.raises(ValueError):
        withdraw(100,-200)

def test_valid_transfer():
    result_from,result_to = transfer(2000,1000,500)
    assert result_from == 1500
    assert result_to == 1500

def test_with_invalid_balance_transfer():
    with pytest.raises(ValueError):
        transfer(1000,500,2500)
def test_with_invalid_amount_tranfer():
    with pytest.raises(ValueError):
        transfer(100,500,0)

def test_calculate_interest_valid():
    expected = 200 * (1 + 100/100) ** 2
    assert calculate_interest(200,100,2) == expected

def test_calculate_interest_invalid_balance():
   with pytest.raises(ValueError):
       calculate_interest(-1,100,2)

def test_calculate_interest_invalid_rate():
   with pytest.raises(ValueError):
       calculate_interest(200,-1,2)


