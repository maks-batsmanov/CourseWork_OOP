from src.vacancy import Vacancy
import pytest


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