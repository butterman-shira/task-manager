from datetime import datetime, timedelta, timezone

import jwt
import pytest

from app.config import SECRET_KEY
from app.security import create_token, decode_token, hash_password, verify_password

USER = {"id": 7, "username": "tester", "role": "developer"}


def test_token_contains_user_details():
    payload = decode_token(create_token(USER))

    assert payload["sub"] == "7"
    assert payload["username"] == "tester"
    assert payload["role"] == "developer"


def test_fake_token_is_rejected():
    fake_token = jwt.encode({"sub": "7", "role": "admin"}, "x" * 32, algorithm="HS256")

    with pytest.raises(jwt.InvalidSignatureError):
        decode_token(fake_token)


def test_expired_token_is_rejected():
    an_hour_ago = datetime.now(timezone.utc) - timedelta(hours=1)
    old_token = jwt.encode({"sub": "7", "exp": an_hour_ago}, SECRET_KEY, algorithm="HS256")

    with pytest.raises(jwt.ExpiredSignatureError):
        decode_token(old_token)


def test_password_is_hashed_and_verified():
    hashed = hash_password("shalom123")

    assert hashed != "shalom123"
    assert verify_password("shalom123", hashed) is True
    assert verify_password("wrong12345", hashed) is False