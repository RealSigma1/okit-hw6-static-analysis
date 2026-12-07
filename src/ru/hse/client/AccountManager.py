from collections import deque
from threading import Lock

from ru.hse.Account import Account
from ru.hse.IAccountDataSource import IAccountDataSource
from ru.hse.IAuthorizationSource import IAuthorizationSource
from ru.hse.OperationException import OperationException
from ru.hse.OperationResponse import OperationResponse


class AccountManager:
    def __init__(
        self,
        serv: IAuthorizationSource | None,
        server_accounts_data: IAccountDataSource | None,
    ):
        if serv is None or server_accounts_data is None:
            raise OperationException(OperationResponse(OperationResponse.NULL_ARGUMENT))
        self.server_auth_data = serv
        self.server_accounts_data = server_accounts_data
        self.exceptions_list: deque[OperationException] = deque()
        self.accounts_lock = Lock()
        self.exceptions_lock = Lock()
        self.active_accounts: dict[str, Account] = {}

    @staticmethod
    def get_encoded_password(password: str | None = None) -> str | None:
        return f"encoded_{password}" if password else None

    def register(self, login: str | None, password: str | None) -> Account | None:
        return self._authorize(login, password, register=True)

    def login(self, login: str | None, password: str | None) -> Account | None:
        return self._authorize(login, password, register=False)

    def _authorize(
        self, login: str | None, password: str | None, register: bool
    ) -> Account | None:
        if not login or not password:
            self._record(OperationResponse(OperationResponse.NULL_ARGUMENT))
            return None
        encoded = self.get_encoded_password(password)
        if encoded is None:
            self._record(OperationResponse(OperationResponse.NULL_ARGUMENT))
            return None

        with self.accounts_lock:
            current = self.active_accounts.get(login)
            if current is not None:
                self._record(self._already_active(current, register))
                return None
            response = self._request_auth(login, encoded, register)
            if (
                response.code == OperationResponse.SUCCEED
                and type(response.body) is int
            ):
                account = Account(login)
                account.active_session = response.body
                account.init_data_storage(self.server_accounts_data)
                self.active_accounts[login] = account
                return account
            self._record(self._auth_error(response, register))
        return None

    @staticmethod
    def _already_active(account: Account, register: bool) -> OperationResponse:
        if register:
            return OperationResponse(OperationResponse.ALREADY_INITIATED)
        return OperationResponse(
            OperationResponse.ALREADY_LOGGED, account.active_session
        )

    def _request_auth(
        self, login: str, password: str, register: bool
    ) -> OperationResponse:
        if register:
            return self.server_auth_data.register(login, password)
        return self.server_auth_data.login(login, password)

    @staticmethod
    def _auth_error(response: OperationResponse, register: bool) -> OperationResponse:
        allowed = {
            OperationResponse.CONNECTION_ERROR,
            OperationResponse.UNDEFINED_ERROR,
        }
        if register:
            allowed.add(OperationResponse.ALREADY_INITIATED)
        else:
            allowed.update(
                {
                    OperationResponse.ALREADY_LOGGED,
                    OperationResponse.NO_USER_INCORRECT_PASSWORD,
                }
            )
        if response.code in allowed:
            return response
        return OperationResponse(OperationResponse.INCORRECT_RESPONSE, response)

    def logout(self, account: Account | None) -> bool:
        if account is None or not account.get_login():
            self._record(OperationResponse(OperationResponse.NULL_ARGUMENT))
            return False
        with self.accounts_lock:
            login = account.get_login()
            active = self.active_accounts.get(login)
            if active is None or active.active_session is None:
                self._record(OperationResponse(OperationResponse.NOT_LOGGED))
                return False
            response = self.server_auth_data.logout(login, active.active_session)
            if response.code == OperationResponse.SUCCEED:
                del self.active_accounts[login]
                return True
            self._record(self._logout_error(response))
        return False

    @staticmethod
    def _logout_error(response: OperationResponse) -> OperationResponse:
        if response.code in {
            OperationResponse.CONNECTION_ERROR,
            OperationResponse.UNDEFINED_ERROR,
            OperationResponse.NOT_LOGGED,
            OperationResponse.INCORRECT_SESSION,
        }:
            return response
        return OperationResponse(OperationResponse.INCORRECT_RESPONSE, response)

    def _record(self, response: OperationResponse) -> None:
        with self.exceptions_lock:
            self.exceptions_list.append(OperationException(response))

    def get_exceptions(self) -> list[OperationException]:
        with self.exceptions_lock:
            return list(self.exceptions_list)
