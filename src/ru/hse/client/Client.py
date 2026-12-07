from ru.hse.Account import Account
from ru.hse.IAccountDataSource import IAccountDataSource
from ru.hse.IAuthorizationSource import IAuthorizationSource
from ru.hse.OperationException import OperationException
from ru.hse.OperationResponse import OperationResponse
from ru.hse.client.AccountManager import AccountManager
from ru.hse.client.ApiClient import ApiClient


class Client:
    def __init__(
        self,
        auth_source: IAuthorizationSource | str | None,
        data_source: IAccountDataSource | None,
    ):
        if isinstance(auth_source, str):
            if data_source is not None:
                raise OperationException(
                    OperationResponse(OperationResponse.NULL_ARGUMENT)
                )
            api = ApiClient(auth_source)
            self.account_manager = AccountManager(api, api)
        else:
            self.account_manager = AccountManager(auth_source, data_source)

    def register(self, login: str | None, password: str | None) -> Account | None:
        before = len(self.account_manager.get_exceptions())
        account = self.account_manager.register(login, password)
        if account is None:
            self._handle_errors(before, {OperationResponse.ALREADY_INITIATED})
        return account

    def login(self, login: str | None, password: str | None) -> Account | None:
        before = len(self.account_manager.get_exceptions())
        account = self.account_manager.login(login, password)
        if account is None:
            self._handle_errors(
                before,
                {
                    OperationResponse.ALREADY_LOGGED,
                    OperationResponse.NO_USER_INCORRECT_PASSWORD,
                },
            )
        return account

    def logout(self, account: Account | None) -> bool:
        before = len(self.account_manager.get_exceptions())
        result = self.account_manager.logout(account)
        if not result:
            self._handle_errors(
                before,
                {OperationResponse.NOT_LOGGED, OperationResponse.INCORRECT_SESSION},
            )
        return result

    def _handle_errors(self, before: int, allowed: set[int]) -> None:
        codes = allowed | {
            OperationResponse.NULL_ARGUMENT,
            OperationResponse.CONNECTION_ERROR,
            OperationResponse.UNDEFINED_ERROR,
        }
        for error in self.account_manager.get_exceptions()[before:]:
            if error.response.code in codes:
                raise error
            print(error)

    @staticmethod
    def get_balance(account: Account) -> float:
        return Client._balance(account.get_balance())

    @staticmethod
    def withdraw(account: Account, amount: float) -> float:
        return Client._balance(account.withdraw(amount))

    @staticmethod
    def deposit(account: Account, amount: float) -> float:
        return Client._balance(account.deposit(amount))

    @staticmethod
    def _balance(response: OperationResponse) -> float:
        if response.code == OperationResponse.SUCCEED and isinstance(
            response.body, float
        ):
            return response.body
        if response.code == OperationResponse.INCORRECT_RESPONSE:
            print(response)
            return float("nan")
        raise OperationException(response)
