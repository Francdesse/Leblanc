from os import name

import pytest


#fixtures:
@pytest.fixture(scope= "function") # run on every test
def functionFixture():
    print("This will run for every test")
    Al = "Jesus"
    yield Al
    print("This will close the 'function fixture' for every test")


@pytest.fixture(scope= "session") # will run once even if there are a million test
def fixtureSession():
    print("This will run once for during the test run")
    name = "Pierre"
    lastName = "Jacque"
    yield name, lastName
    print("This will close the 'session' for every test")

def test_firstTest(functionFixture,fixtureSession):
    print("test_firstTest")
    assert functionFixture in "Jesus is king"

def test_secondTest(functionFixture,fixtureSession):
    name, lastName = fixtureSession # you have to call and pass the data from the fixture
    print(f"his name is {name}, and his last name is {lastName}")