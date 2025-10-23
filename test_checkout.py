import pytest
from Checkout import Checkout

@pytest.fixture()
def checkout():
    checkout = Checkout()
    checkout.addItemPrice("a", 1)
    checkout.addItemPrice("b", 2)
    return checkout
#def test_CanInstantiateCheckout():
#    co = Checkout()
'''
can remove these two because they are being duplicated in the cancalculate total
def test_CanAdditemPrice(checkout):
    checkout.addItemPrice("a", 1)

def test_CanAdditem(checkout):
    checkout.addItem("a")
'''
def test_CanCalculateTotal(checkout):
    checkout.addItem("a")
    assert checkout.calculateTotal() == 1

def test_GetCorrectTotalAfterMultipleItems(checkout):
    checkout.addItem("a")
    checkout.addItem("b")
    assert checkout.calculateTotal() == 3

def canAddDiscountRule(checkout):
    checkout.addDiscount("a", 3,2)


def test_canApplyDiscountRule(checkout):
    checkout.addDiscount("a", 3,2)
    checkout.addItem("a")
    checkout.addItem("a")
    checkout.addItem("a")
    assert checkout.calculateTotal() == 2

def test_ExceptionWithBadItem(checkout):
    with pytest.raises(Exception):
        checkout.addItem("c")

#my new test case: tests multiple items with mixed discounts and no discounts
def test_canApplyDiscountWithOtherItems(checkout):
    checkout.addDiscount("a", 3, 2)
    for _ in range(3):
        checkout.addItem("a")
    for _ in range(2):
        checkout.addItem("b")
    assert checkout.calculateTotal() == 6
  