# Parts Unlimited (Python)

Минимальный интернет-магазин автозапчастей на **Python + Flask** с юнит-тестами
(**pytest**). Создан как лёгкий аналог приложения Parts Unlimited (ASP.NET) из
лабораторной работы по Azure DevOps, чтобы показать CI/CD на **GitHub Actions** без
облака Azure.

## Структура

```
store.py            — бизнес-логика (товары, корзина, поиск, итог)
app.py              — Flask-приложение (REST API)
tests/test_store.py — юнит-тесты логики
tests/test_app.py   — тесты API через Flask test client
requirements.txt    — зависимости (flask, pytest)
.github/workflows/  — CI/CD конвейеры GitHub Actions
```

## Запуск локально

```bash
pip install -r requirements.txt
python -m pytest -v            # прогнать тесты
python app.py                  # запустить сайт на http://127.0.0.1:5000
```

## Конвейеры GitHub Actions

| Файл | Аналог в Azure DevOps | Что делает |
|---|---|---|
| `ci-build.yml` | Тема 4.1 (Build) | установка зависимостей → проверка синтаксиса → тесты → артефакт `drop` |
| `ci-cd.yml` | Тема 4.2 (YAML, stages) | стадия Build + стадия Deploy с передачей артефакта |
| `self-hosted-runner.yml` | Тема 4.0 (агент) | проверка self-hosted runner (capabilities) |
