import pytest
from pydantic import ValidationError

from app.schemas import LoginRequest, TaskCreate, TaskUpdate, UserCreate


@pytest.mark.parametrize(
    "schema,payload",
    [
        (
            UserCreate,
            {"email": "blank@example.com", "username": "   ", "password": "securepass"},
        ),
        (LoginRequest, {"username": "   ", "password": "securepass"}),
        (TaskCreate, {"title": "   "}),
        (TaskUpdate, {"title": "   "}),
    ],
)
def test_text_fields_reject_blank_values(schema, payload):
    with pytest.raises(ValidationError):
        schema(**payload)
