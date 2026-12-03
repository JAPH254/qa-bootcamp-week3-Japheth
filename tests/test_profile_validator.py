import pytest
from profile_validator import is_notified


@pytest.mark.parametrize(
    "user, expected",
    [
        (
            {
                "id": 1,
                "username": "john",
                "settings": {"notifications": True}
            },
            True
        ),
        (
            {
                "id": 2,
                "username": "Isaac"
            },
            False
        ),
        (
            {
                "id": 3,
                "username": "Elizabeth",
                "settings": {}
            },
            False
        ),
        (
            {
                "id": 4,
                "username": "Mary",
                "settings": {"notifications": False}
            },
            False
        ),
    ]
)
def test_is_notified(user, expected):
    assert is_notified(user) is expected