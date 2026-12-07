# ДЗ 6. Статический анализ и CI

Для проверки нужны Python 3.12 и Java 21. Тесты сами запускают сервер из папки `server` на порту 7000. Порт должен быть свободен.

```sh
python -m pip install -r requirements.txt -r requirements-dev.txt
python scripts/checks.py reports/ci.md
```

Если `java` в PATH указывает на другую версию, задайте `JAVA_EXECUTABLE` с путём к Java 21. Если уже запущен отдельный тестовый сервер, его адрес можно передать в `SERVER_URL`.

Разбор правок находится в `REPORT.md`. В папке `reports` лежит вывод анализаторов до и после правок, а также сводка по тестам.

Workflow в `.github/workflows/static-analysis.yml` запускается при `push` и `pull_request`. После запуска сводка появляется на странице запуска в Actions, а файл отчёта доступен как `static-analysis-report`.
