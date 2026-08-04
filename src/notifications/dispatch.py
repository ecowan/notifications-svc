from pydantic import BaseModel


class Message(BaseModel):
    to: str
    channel: str
    body: str


VALID_CHANNELS = {"email", "sms", "push"}


def validate(msg: Message) -> bool:
    if msg.channel not in VALID_CHANNELS:
        raise ValueError("unsupported channel: %s" % msg.channel)
    return bool(msg.to) and bool(msg.body)
