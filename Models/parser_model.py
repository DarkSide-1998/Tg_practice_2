from dataclasses import dataclass


@dataclass(frozen=True)
class ParserModel:
    message_id: int
    username: str
    date_time_send: str
    text: str