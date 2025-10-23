'''
test fixtures have 4 scopes which specify how often the fixture will be called
function - once per test function (default)
class - once per test class 
module - once per module
session - once per test session
'''
import pytest

@pytest.fixture(scope="module", autouse=True)
def setupModule2():
    print("\nSetup Module 2")

@pytest.fixture(scope="class", autouse=True)
def setupClass2():
    print("\nSetup Class 2")

@pytest.fixture(scope="function", autouse=True)
def setupFunction2():
    print("\nSetup Function 2")

class TestClass:
    def test_it(self):
        print("Executing test_it")
        assert True

    def test_it2(self):
        print("Executing test_it2")
        assert True