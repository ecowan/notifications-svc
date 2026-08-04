import pytest
from notifications.dispatch import validate, Message


def test_valid_email():
    assert validate(Message(to="a@b.com", channel="email", body="hi"))


def test_bad_channel_raises():
    with pytest.raises(ValueError):
        validate(Message(to="a@b.com", channel="carrier-pigeon", body="hi"))
