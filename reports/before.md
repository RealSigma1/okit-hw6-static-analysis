# Вывод до исправлений

Ниже приведены строки из исходного прогона. Большой diff Black и повторяющиеся места в трассировках сокращены.

## Black

Код возврата 123.
```text
$ python -m black --check --diff --workers 1 src tests
would reformat .\src\ru\hse\Account.py
error: cannot format .\src\ru\hse\client\AccountManager.py: cannot use --safe with this file; failed to parse source file AST: unindent does not match any outer indentation level (<unknown>, line 117)
would reformat .\src\ru\hse\client\ApiClient.py
would reformat .\src\ru\hse\client\Client.py
would reformat .\src\ru\hse\IAccountDataSource.py
would reformat .\src\ru\hse\IAuthorizationSource.py
would reformat .\src\ru\hse\OperationException.py
would reformat .\src\ru\hse\OperationResponse.py
would reformat .\tests\ru\hse\client\TestServerClientSystem.py
would reformat .\tests\ru\hse\client\TestServerlessAccountManagerAuth.py
would reformat .\tests\ru\hse\client\TestServerlessAccountModuleData.py
would reformat .\tests\ru\hse\client\TestServerlessClientIntegrationAuth.py
would reformat .\tests\ru\hse\client\TestServerlessClientIntegrationData.py
12 files would be reformatted, 4 files would be left unchanged, 1 file would fail to reformat.
```

## Flake8

Код возврата 1.
```text
$ python -m flake8 src --extend-ignore=CCR001
src\ru\hse\Account.py:1:1: F401 'string' imported but unused
src\ru\hse\Account.py:15:13: F821 undefined name 'random'
src\ru\hse\Account.py:31:80: E501 line too long (81 > 79 characters)
src\ru\hse\Account.py:40:80: E501 line too long (83 > 79 characters)
src\ru\hse\Account.py:45:80: E501 line too long (82 > 79 characters)
src\ru\hse\Account.py:47:80: E501 line too long (80 > 79 characters)
src\ru\hse\Account.py:55:80: E501 line too long (80 > 79 characters)
src\ru\hse\Account.py:65:80: E501 line too long (82 > 79 characters)
src\ru\hse\Account.py:67:80: E501 line too long (80 > 79 characters)
src\ru\hse\Account.py:86:80: E501 line too long (82 > 79 characters)
src\ru\hse\Account.py:88:80: E501 line too long (80 > 79 characters)
src\ru\hse\Account.py:91:37: W292 no newline at end of file
src\ru\hse\IAccountDataSource.py:8:80: E501 line too long (86 > 79 characters)
src\ru\hse\IAccountDataSource.py:12:80: E501 line too long (85 > 79 characters)
src\ru\hse\IAccountDataSource.py:17:13: W292 no newline at end of file
src\ru\hse\IAuthorizationSource.py:21:13: W292 no newline at end of file
src\ru\hse\OperationException.py:9:34: W292 no newline at end of file
src\ru\hse\OperationResponse.py:3:1: F401 'typing.Optional' imported but unused
src\ru\hse\OperationResponse.py:3:1: F401 'typing.Union' imported but unused
src\ru\hse\OperationResponse.py:5:1: F401 'javaobj' imported but unused
src\ru\hse\OperationResponse.py:9:1: F401 'javaobj.v2.transformers.JavaInt' imported but unused
src\ru\hse\OperationResponse.py:67:80: E501 line too long (93 > 79 characters)
src\ru\hse\OperationResponse.py:69:80: E501 line too long (86 > 79 characters)
src\ru\hse\OperationResponse.py:69:82: E203 whitespace before ':'
src\ru\hse\OperationResponse.py:87:80: E501 line too long (81 > 79 characters)
src\ru\hse\OperationResponse.py:130:1: E305 expected 2 blank lines after class or function definition, found 1
src\ru\hse\OperationResponse.py:130:80: E501 line too long (102 > 79 characters)
src\ru\hse\OperationResponse.py:131:80: E501 line too long (125 > 79 characters)
src\ru\hse\OperationResponse.py:132:80: E501 line too long (103 > 79 characters)
src\ru\hse\OperationResponse.py:133:80: E501 line too long (93 > 79 characters)
src\ru\hse\OperationResponse.py:134:80: E501 line too long (107 > 79 characters)
src\ru\hse\OperationResponse.py:135:80: E501 line too long (87 > 79 characters)
src\ru\hse\OperationResponse.py:136:80: E501 line too long (89 > 79 characters)
src\ru\hse\OperationResponse.py:137:80: E501 line too long (101 > 79 characters)
src\ru\hse\OperationResponse.py:138:80: E501 line too long (107 > 79 characters)
src\ru\hse\OperationResponse.py:139:80: E501 line too long (100 > 79 characters)
src\ru\hse\OperationResponse.py:140:80: E501 line too long (105 > 79 characters)
src\ru\hse\OperationResponse.py:140:106: W292 no newline at end of file
src\ru\hse\client\AccountManager.py:117:75: E999 IndentationError: unindent does not match any outer indentation level
src\ru\hse\client\ApiClient.py:1:1: F401 'contextlib.closing' imported but unused
src\ru\hse\client\ApiClient.py:2:1: F401 'urllib.parse.urlencode' imported but unused
src\ru\hse\client\ApiClient.py:16:80: E501 line too long (86 > 79 characters)
src\ru\hse\client\ApiClient.py:17:80: E501 line too long (84 > 79 characters)
src\ru\hse\client\ApiClient.py:31:16: F821 undefined name 'timeout'
src\ru\hse\client\ApiClient.py:36:80: E501 line too long (81 > 79 characters)
src\ru\hse\client\ApiClient.py:41:5: E303 too many blank lines (2)
src\ru\hse\client\ApiClient.py:58:80: E501 line too long (81 > 79 characters)
src\ru\hse\client\ApiClient.py:69:80: E501 line too long (111 > 79 characters)
src\ru\hse\client\ApiClient.py:73:80: E501 line too long (81 > 79 characters)
src\ru\hse\client\ApiClient.py:89:80: E501 line too long (81 > 79 characters)
src\ru\hse\client\ApiClient.py:95:1: W293 blank line contains whitespace
src\ru\hse\client\ApiClient.py:114:80: E501 line too long (81 > 79 characters)
src\ru\hse\client\ApiClient.py:134:80: E501 line too long (81 > 79 characters)
src\ru\hse\client\ApiClient.py:136:80: W292 no newline at end of file
src\ru\hse\client\Client.py:11:80: E501 line too long (83 > 79 characters)
src\ru\hse\client\Client.py:103:28: W292 no newline at end of file
```

## Когнитивная сложность

Код возврата 1.
```text
$ python -m flake8 src --select=CCR001 --max-cognitive-complexity=7
src\ru\hse\Account.py:25:5: CCR001 Cognitive complexity is too high (11 > 7)
src\ru\hse\Account.py:49:5: CCR001 Cognitive complexity is too high (8 > 7)
src\ru\hse\Account.py:69:5: CCR001 Cognitive complexity is too high (9 > 7)
src\ru\hse\OperationResponse.py:56:5: CCR001 Cognitive complexity is too high (8 > 7)
```

## Pyrefly

Код возврата 1.
```text
$ python -m pyrefly check --config pyrefly.toml
ERROR .\pyrefly.toml: TOML parse error at line 1, column 1
unknown variant `bad-override-param-name`
```

## Vulture

Код возврата 3.
```text
$ python -m vulture src
src\ru\hse\client\AccountManager.py:117: unindent does not match any outer indentation level at "def call_login(self, login: str, password: str) -> OperationResponse:"
src\ru\hse\Account.py:2: unused import 'Optional' (90% confidence)
src\ru\hse\Account.py:8: unused class 'Account' (60% confidence)
src\ru\hse\Account.py:19: unused method 'get_login' (60% confidence)
src\ru\hse\Account.py:22: unused method 'get_active_session' (60% confidence)
src\ru\hse\Account.py:60: unreachable code after 'return' (100% confidence)
src\ru\hse\Account.py:90: unused method 'init_data_storage' (60% confidence)
src\ru\hse\client\ApiClient.py:1: unused import 'closing' (90% confidence)
src\ru\hse\client\ApiClient.py:2: unused import 'urlencode' (90% confidence)
src\ru\hse\client\ApiClient.py:93: unused method 'ping_server' (60% confidence)
src\ru\hse\client\ApiClient.py:96: unused method 'ping' (60% confidence)
src\ru\hse\client\ApiClient.py:96: unused variable 'retry_count' (100% confidence)
src\ru\hse\client\Client.py:7: unused class 'Client' (60% confidence)
src\ru\hse\client\Client.py:16: unused method 'get_account_manager' (60% confidence)
src\ru\hse\IAuthorizationSource.py:19: unused method 'ping' (60% confidence)
src\ru\hse\IAuthorizationSource.py:20: unused variable 'retry_count' (100% confidence)
src\ru\hse\OperationResponse.py:3: unused import 'Optional' (90% confidence)
src\ru\hse\OperationResponse.py:3: unused import 'Union' (90% confidence)
src\ru\hse\OperationResponse.py:5: unused import 'javaobj' (90% confidence)
src\ru\hse\OperationResponse.py:9: unused import 'JavaInt' (90% confidence)
src\ru\hse\OperationResponse.py:28: unused variable 'ACCOUNT_MANAGER_RESPONSE' (60% confidence)
src\ru\hse\OperationResponse.py:29: unused variable 'NO_USER_INCORRECT_PASSWORD_RESPONSE' (60% confidence)
src\ru\hse\OperationResponse.py:30: unused variable 'UNDEFINED_ERROR_RESPONSE' (60% confidence)
src\ru\hse\OperationResponse.py:33: unused variable 'SUCCEED_RESPONSE' (60% confidence)
src\ru\hse\OperationResponse.py:34: unused variable 'NO_MONEY_RESPONSE' (60% confidence)
src\ru\hse\OperationResponse.py:35: unused variable 'ENCODING_ERROR_RESPONSE' (60% confidence)
src\ru\hse\OperationResponse.py:36: unused variable 'ALREADY_INITIATED_RESPONSE' (60% confidence)
src\ru\hse\OperationResponse.py:37: unused variable 'NULL_ARGUMENT_EXCEPTION' (60% confidence)
src\ru\hse\OperationResponse.py:70: unsatisfiable 'if' condition (100% confidence)
src\ru\hse\OperationResponse.py:114: unused function 'helper_function' (60% confidence)
src\ru\hse\OperationResponse.py:117: unreachable code after 'return' (100% confidence)
src\ru\hse\OperationResponse.py:130: unused attribute 'ACCOUNT_MANAGER_RESPONSE' (60% confidence)
src\ru\hse\OperationResponse.py:131: unused attribute 'NO_USER_INCORRECT_PASSWORD_RESPONSE' (60% confidence)
src\ru\hse\OperationResponse.py:132: unused attribute 'UNDEFINED_ERROR_RESPONSE' (60% confidence)
src\ru\hse\OperationResponse.py:135: unused attribute 'SUCCEED_RESPONSE' (60% confidence)
src\ru\hse\OperationResponse.py:136: unused attribute 'NO_MONEY_RESPONSE' (60% confidence)
src\ru\hse\OperationResponse.py:137: unused attribute 'ENCODING_ERROR_RESPONSE' (60% confidence)
src\ru\hse\OperationResponse.py:138: unused attribute 'ALREADY_INITIATED_RESPONSE' (60% confidence)
src\ru\hse\OperationResponse.py:139: unused attribute 'NULL_ARGUMENT_EXCEPTION' (60% confidence)
```

## Bandit

Код возврата 1.
```text
$ python -m bandit -r src
>> Issue: [B311:blacklist] Standard pseudo-random generators are not suitable for security/cryptographic purposes.
   Location: src\ru\hse\Account.py:15:12
>> Issue: [B403:blacklist] Consider possible security implications associated with pickle module.
   Location: src\ru\hse\OperationResponse.py:2:0
>> Issue: [B404:blacklist] Consider possible security implications associated with the subprocess module.
   Location: src\ru\hse\client\ApiClient.py:4:0
>> Issue: [B113:request_without_timeout] Call to requests without timeout
   Location: src\ru\hse\client\ApiClient.py:25:23
>> Issue: [B501:request_with_no_cert_validation] Call to requests with verify=False disabling SSL certificate checks, security issue.
   Location: src\ru\hse\client\ApiClient.py:53:23
>> Issue: [B113:request_without_timeout] Call to requests without timeout
   Location: src\ru\hse\client\ApiClient.py:49:23
>> Issue: [B113:request_without_timeout] Call to requests without timeout
   Location: src\ru\hse\client\ApiClient.py:69:23
>> Issue: [B113:request_without_timeout] Call to requests without timeout
   Location: src\ru\hse\client\ApiClient.py:81:23
>> Issue: [B602:subprocess_popen_with_shell_equals_true] subprocess call with shell=True identified, security issue.
   Location: src\ru\hse\client\ApiClient.py:94:15
>> Issue: [B602:subprocess_popen_with_shell_equals_true] subprocess call with shell=True identified, security issue.
   Location: src\ru\hse\client\ApiClient.py:97:15
>> Issue: [B113:request_without_timeout] Call to requests without timeout
   Location: src\ru\hse\client\ApiClient.py:105:23
>> Issue: [B113:request_without_timeout] Call to requests without timeout
   Location: src\ru\hse\client\ApiClient.py:125:23
```

## Pytest

Код возврата 2.
```text
$ python -m pytest -q
E   IndentationError: unindent does not match any outer indentation level
E   IndentationError: unindent does not match any outer indentation level
E   IndentationError: unindent does not match any outer indentation level
E   IndentationError: unindent does not match any outer indentation level
ERROR tests/ru/hse/client/TestServerClientSystem.py
ERROR tests/ru/hse/client/TestServerlessAccountManagerAuth.py
ERROR tests/ru/hse/client/TestServerlessClientIntegrationAuth.py
ERROR tests/ru/hse/client/TestServerlessClientIntegrationData.py
!!!!!!!!!!!!!!!!!!! Interrupted: 4 errors during collection !!!!!!!!!!!!!!!!!!!
```

## Типы после минимальной правки конфига и отступа

Здесь клиент ещё исходный. Исправлены только отступ `call_register` и имя правила в конфиге, чтобы анализатор смог работать.
```text
ERROR Could not find name `random` [unknown-name]
  --> src\ru\hse\Account.py:15:13
ERROR Cannot set item in `list[None]` [unsupported-operation]
  --> src\ru\hse\Account.py:17:13
ERROR Expected a callable, got `str` [not-callable]
   --> src\ru\hse\OperationResponse.py:103:20
ERROR Argument `str | None` is not assignable to parameter `password` with type `str` in function `AccountManager.call_register` [bad-argument-type]
  --> src\ru\hse\client\AccountManager.py:52:50
ERROR Expected 1 positional argument, got 2 in function `ru.hse.OperationException.OperationException.__init__` [bad-argument-count]
  --> src\ru\hse\client\AccountManager.py:65:106
ERROR Argument `str | None` is not assignable to parameter `password` with type `str` in function `AccountManager.call_login` [bad-argument-type]
  --> src\ru\hse\client\AccountManager.py:80:47
ERROR Expected 1 positional argument, got 2 in function `ru.hse.OperationException.OperationException.__init__` [bad-argument-count]
  --> src\ru\hse\client\AccountManager.py:94:106
ERROR Argument `Unknown | None` is not assignable to parameter `active_session` with type `int` in function `ru.hse.IAuthorizationSource.IAuthorizationSource.logout` [bad-argument-type]
   --> src\ru\hse\client\AccountManager.py:142:70
ERROR Missing argument `resp` in function `ru.hse.OperationException.OperationException.__init__` [missing-argument]
   --> src\ru\hse\client\AccountManager.py:174:63
ERROR Unexpected keyword argument `code` in function `ru.hse.OperationException.OperationException.__init__` [unexpected-keyword]
   --> src\ru\hse\client\AccountManager.py:174:64
ERROR Unexpected keyword argument `body` in function `ru.hse.OperationException.OperationException.__init__` [unexpected-keyword]
   --> src\ru\hse\client\AccountManager.py:174:107
ERROR Could not find name `timeout` [unknown-name]
  --> src\ru\hse\client\ApiClient.py:31:16
ERROR Argument `Literal['5']` is not assignable to parameter `seconds` with type `SupportsIndex | float` in function `time.sleep` [bad-argument-type]
  --> src\ru\hse\client\ApiClient.py:33:28
ERROR Class member `ApiClient.deposit` overrides parent class `IAccountDataSource` in an inconsistent manner [bad-param-name-override]
  --> src\ru\hse\client\ApiClient.py:41:9
ERROR Cannot index into `Collection[OperationException]` [bad-index]
  --> src\ru\hse\client\Client.py:23:19
ERROR Cannot index into `Collection[OperationException]` [bad-index]
  --> src\ru\hse\client\Client.py:40:19
ERROR Cannot index into `Collection[OperationException]` [bad-index]
  --> src\ru\hse\client\Client.py:58:19
 INFO 17 errors
```
