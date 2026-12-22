
def test_basic_math():
    assert 2 + 2 == 4


def test_python_is_running():
    import sys
    assert sys.version_info >= (3, 12)
