'''
built in assert statement for performing verifications in a unit test
comparison operators can be used with assert statements
==, !=, >, <, >=, <=
'''

def test_Intassert():
    assert 5 == 5

def test_Stringassert():
    assert "hello" == "hello"

def test_Floatassert():
    assert 5.5 == 5.5   

def test_arrayAssert():
    assert [1,2,3] == [1,2,3]

def test_dictAssert():
    assert {"name":"harsh","age":20} == {"name":"harsh","age":20}