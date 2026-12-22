def test_python_runs():
    assert 1 + 1 == 2


def test_string():
    assert "AI" == "AI"


def test_list():
    numbers = [1, 2, 3]
    assert len(numbers) == 3


def test_boolean():
    assert True


def test_dictionary():
    student = {"name": "mahy"}
    assert student["name"] == "mahy"
