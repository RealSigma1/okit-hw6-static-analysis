# Результаты проверок

## Black

Код возврата 0.

````text
$ python -m black --check --diff --workers 1 src tests
All done! ✨ 🍰 ✨
17 files would be left unchanged.
````

## Flake8

Код возврата 0.

````text
$ python -m flake8 src --extend-ignore=CCR001

````

## Когнитивная сложность

Код возврата 0.

````text
$ python -m flake8 src --select=CCR001 --max-cognitive-complexity=7

````

## Pyrefly

Код возврата 0.

````text
$ python -m pyrefly check --config pyrefly.toml
 WARN PYTHONPATH environment variable is set to `<local dependencies>`. Checks in other environments may not include these paths.
 INFO Checking project configured at `.\pyrefly.toml`
 INFO 0 errors
````

## Vulture

Код возврата 0.

````text
$ python -m vulture src

````

## Bandit

Код возврата 0.

````text
$ python -m bandit -r src
[main]	INFO	profile include tests: None
[main]	INFO	profile exclude tests: None
[main]	INFO	cli include tests: None
[main]	INFO	cli exclude tests: None
[main]	INFO	running on Python 3.12.14
Run started:2026-12-04 14:28:02.177317+00:00

Test results:
	No issues identified.

Code scanned:
	Total lines of code: 377
	Total lines skipped (#nosec): 0
	Total potential issues skipped due to specifically being disabled (e.g., #nosec BXXX): 0

Run metrics:
	Total issues (by severity):
		Undefined: 0
		Low: 0
		Medium: 0
		High: 0
	Total issues (by confidence):
		Undefined: 0
		Low: 0
		Medium: 0
		High: 0
Files skipped (0):
````

## Pytest

Код возврата 0.

````text
$ python -m pytest -q
.......................................................................  [100%]
71 passed in 2.99s
````
