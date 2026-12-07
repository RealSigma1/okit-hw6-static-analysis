from ru.hse.IAccountDataSource import IAccountDataSource
from ru.hse.OperationResponse import OperationResponse


class Account:
    def __init__(self, login: str):
        self.login = login
        self.storage: IAccountDataSource | None = None
        self.active_session: int | None = None

    def get_login(self) -> str:
        return self.login

    def withdraw(self, amount: float) -> OperationResponse:
        if self.storage is None:
            return OperationResponse(OperationResponse.CONNECTION_ERROR)
        if self.active_session is None:
            return OperationResponse(OperationResponse.NOT_LOGGED)
        response = self.storage.withdraw(self.login, self.active_session, amount)
        return self._check_response(response, allow_no_money=True)

    def deposit(self, amount: float) -> OperationResponse:
        if self.storage is None:
            return OperationResponse(OperationResponse.CONNECTION_ERROR)
        if self.active_session is None:
            return OperationResponse(OperationResponse.NOT_LOGGED)
        response = self.storage.deposit(self.login, self.active_session, amount)
        return self._check_response(response, allow_incorrect_session=False)

    def get_balance(self) -> OperationResponse:
        if self.storage is None:
            return OperationResponse(OperationResponse.CONNECTION_ERROR)
        if self.active_session is None:
            return OperationResponse(OperationResponse.NOT_LOGGED)
        response = self.storage.get_balance(self.login, self.active_session)
        return self._check_response(response)

    @staticmethod
    def _check_response(
        response: OperationResponse,
        allow_no_money: bool = False,
        allow_incorrect_session: bool = True,
    ) -> OperationResponse:
        code = response.code
        if code == OperationResponse.UNDEFINED_ERROR:
            return response
        if code in {OperationResponse.CONNECTION_ERROR, OperationResponse.NOT_LOGGED}:
            return OperationResponse(code)
        if allow_incorrect_session and code == OperationResponse.INCORRECT_SESSION:
            return OperationResponse(code)
        balance_codes = {OperationResponse.SUCCEED}
        if allow_no_money:
            balance_codes.add(OperationResponse.NO_MONEY)
        if code in balance_codes and isinstance(response.body, float):
            return response
        return OperationResponse(OperationResponse.INCORRECT_RESPONSE, response)

    def init_data_storage(self, accounts_data: IAccountDataSource) -> None:
        self.storage = accounts_data
