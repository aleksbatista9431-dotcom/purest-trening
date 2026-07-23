from calculator import add
import pytest








def test_add():
    assert add(2, 3) == 5






@pytest.mark.parametrize("a, b, expected", [

    (1, 1, 2),
    (0, 5, 5),
    (-1, 1, 0)
])

def test_param(a, b, expected):
    assert add(a, b) == expected



@pytest.fixture
def setup_teardown():
    print("setup teardown")
    yield
    print("teardown setup")

def test_with_setup(setup_teardown):

    assert add(1, 1) ==2



@pytest.mark.skip
def test_skipped():
    assert False


@pytest.mark.xfail
def test_expexted_fail():
    assert 1 == 2



@pytest.fixture(scope="module")
def module_fixture():
    print("module setup")
    yield
    print("module teardown")



def test_module_one(module_fixture):
    assert add(1, 2) == 3

def test_module_two(module_fixture):
    assert add(4, 3) == 7



