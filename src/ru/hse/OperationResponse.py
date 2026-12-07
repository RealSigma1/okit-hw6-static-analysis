import base64
from io import BytesIO

from javaobj import load


class OperationResponse:
    SUCCEED = 0
    ALREADY_LOGGED = 1
    NOT_LOGGED = 2
    NO_USER_INCORRECT_PASSWORD = 3
    INCORRECT_RESPONSE = 4
    UNDEFINED_ERROR = 5
    INCORRECT_SESSION = 6
    NO_MONEY = 7
    ENCODING_ERROR = 8
    ALREADY_INITIATED = 9
    NULL_ARGUMENT = 10
    CONNECTION_ERROR = 11

    def __init__(self, code: int, body: object = None):
        self.code = code
        self.body = body

    @classmethod
    def from_string(cls, text: str) -> "OperationResponse":
        try:
            if "|" not in text:
                code = int(text)
                if code >= 0:
                    return cls(code)
                return cls(cls.UNDEFINED_ERROR, text)
            code_text, mode, payload = text.split("|", 2)
            return cls(int(code_text), cls._read_body(mode, payload))
        except Exception:
            return cls(cls.UNDEFINED_ERROR, text)

    @classmethod
    def _read_body(cls, mode: str, payload: str) -> object:
        if mode == "1":
            return payload
        if mode == "2":
            stream = BytesIO(base64.b64decode(payload, validate=True))
            value = load(stream).value
            if type(value) in (int, float, bool):
                return value
        if mode == "3":
            return cls.from_string(payload)
        raise ValueError("Неподдерживаемый формат ответа")

    @classmethod
    def code_to_error_message(cls, code: int) -> str:
        messages = {
            cls.SUCCEED: "SUCCEED",
            cls.ALREADY_LOGGED: "ALREADY LOGGED OR REGISTERED",
            cls.NOT_LOGGED: "NOT LOGGED",
            cls.NO_USER_INCORRECT_PASSWORD: "INCORRECT PASSWORD OR NO SUCH USER",
            cls.INCORRECT_RESPONSE: "INCORRECT RESPONCE",
            cls.UNDEFINED_ERROR: "UNDEFINED ERROR",
            cls.INCORRECT_SESSION: "INCORRECT SESSION NUMBER",
            cls.NO_MONEY: "NOT ENOUGH MONEYS ON BALANCE",
            cls.ENCODING_ERROR: "ENCODING CANNOT BE MADE",
            cls.ALREADY_INITIATED: "ACCOUNT WAS ALREADY INITIATED",
            cls.NULL_ARGUMENT: "Null argument is prohibited",
            cls.CONNECTION_ERROR: "No connection to server",
        }
        return messages.get(code, f"CODE_{code}")

    def __str__(self) -> str:
        message = self.code_to_error_message(self.code)
        if self.body is not None:
            return f"{message}[{self.body}]"
        return message
