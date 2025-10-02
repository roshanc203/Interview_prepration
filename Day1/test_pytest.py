# class Testclass:
#     def testmethod1(self):
#         print("This is method one")
#     def testmethod2(self):
#         print("This is method two")
#
#
import pytest

@pytest.mark.dependency()
@pytest.mark.order(1)
def test_open_app():
    print("App opened")
    assert  False

pytest.mark.dependency(depends=['test_login_app'])
@pytest.mark.order(3)
def test_dashboard():
    print("Dashboard Loaded")

@pytest.mark.dependency(depends=['test_open_app'])
@pytest.mark.order(2)
def test_login_app():
    print("Login Sucessful")




