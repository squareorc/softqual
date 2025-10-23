import pytest

@pytest.fixture()
def setup():
    print("\nSetup")

def test1(setup):
    print("Executing test1")
    assert True

@pytest.mark.usefixtures("setup")
def test2():
    print("Executing test2")
    assert True

"""
addfinalizer allows for multiple finalization functions to be registered within a single fixture.
"""
