import pytest
from bank_app import deposit, withdraw,transfer,calculate_interest,check_loan_eligibility
def test_positive_amount():
    assert deposit(222,221) == 443

def test_zero_amount():
    with pytest.raises(ValueError):
        deposit(1000,0)
def test_negative_amount():
    with pytest.raises(ValueError):
        deposit(1000,-50)

def test_more_than_balance():
    with pytest.raises(ValueError):
        withdraw(2000,3000)


def test_transfer_between_accunts_success():
    result_from,result_to =  transfer(1000,500,200)
    assert result_from == 800
    assert result_to == 700

def test_transfer_between_accunts_fail():
    with pytest.raises(ValueError):
        transfer(200,100,300)


def test_interest_calculation():
    expected = 1000 * (1 + 5/100)**2
    assert calculate_interest(1000,5,2) == pytest.approx(expected)

def test_loan_eligible():
    assert check_loan_eligibility(6000, 750) == True

def test_loan_balance_not_enough():
    assert check_loan_eligibility(5000, 700) == False

def test_loan_low_credit_score():
    assert check_loan_eligibility(7000, 650) == False

def test_loan_balance_and_credit_low():
    assert check_loan_eligibility(4000, 600) == False