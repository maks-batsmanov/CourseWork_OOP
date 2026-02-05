import pytest

from src.vacancy import Vacancy


def test_init_vacancy_success():
    vacancy = Vacancy("tester", "http//1234", 50000, "testing")
    assert vacancy.name == "tester"
    assert vacancy.url == "http//1234"
    assert vacancy.salary == 50000
    assert vacancy.requirement == "testing"


@pytest.mark.parametrize(
    "name, url, salary, requirement, expected_exception", [
        ("", "http//", 10000, "testing", ValueError),
        ("test", None, 10000, "testing", ValueError),
        ("test", "http//", "", "testing", TypeError),
        ("test", "http//", -100, "testing", ValueError),
        ("test", "http//", 20000, 0, TypeError)
    ]
)
def test_vacancy_error(name, url, salary, requirement, expected_exception):
    with pytest.raises(expected_exception):
        Vacancy(name, url, salary, requirement)


def test_vacancy_eq():
    v1 = Vacancy("test", "http/test", 150000, "test")
    v2 = Vacancy("test", "http/test", 90000, "test")
    v3 = Vacancy("testing", "http/test", 90000, "testing")
    v4 = {"test", "http/test", 0, "test"}

    result_true = v2 == v3
    result_false = v1 == v2

    assert result_true is True
    assert result_false is False

    result_not_implemented = v1.__eq__(v4)
    assert result_not_implemented is NotImplemented


def test_vacancy_gt():
    v1 = Vacancy("test", "http/test", 150000, "test")
    v2 = Vacancy("test", "http/test", 90000, "test")
    v3 = {"test", "http/test", 0, "test"}

    result_true = v1 > v2
    result_false = v2 > v1

    assert result_true is True
    assert result_false is False

    result_not_implemented = v1.__gt__(v3)
    assert result_not_implemented is NotImplemented


def test_vacancy_lt():
    v1 = Vacancy("test", "http/test", 150000, "test")
    v2 = Vacancy("test", "http/test", 90000, "test")
    v3 = {"test", "http/test", 0, "test"}

    result_true = v2 < v1
    result_false = v1 < v2

    assert result_true is True
    assert result_false is False

    result_not_implemented = v1.__lt__(v3)
    assert result_not_implemented is NotImplemented
