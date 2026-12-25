# Участие в проекте

## Подготовка

Установите Git и [uv](https://docs.astral.sh/uv/getting-started/installation/). Инструменты требуют Python 3.11+.

```sh
uv sync --locked
uv run --locked pre-commit install
```

## Проверки

```sh
uv run --locked pre-commit run --all-files
uv run --locked python -m unittest discover -s tests
```

CI проверяет метаданные модов, JSON, границы репозитория и стиль Python через Ruff; затем запускает тесты на Windows и Linux. Для изменения игровых файлов отдельно нужна проверка в игре.

## Ветки и PR

- Ветка задачи от `develop`: `<type>/<description>`, например `feat/mod-name-translation`.
- PR в `develop` объединяем через **Squash and merge**.
- Релизный PR из `develop` в `main` объединяем через **Create a merge commit**.
- Изменения перевода относятся к одному каталогу мода, общие изменения инструментов не требуют изменения версий всех модов.
- Обычные ошибки и предложения оформляйте через Issues, указывая мод и версию; уязвимости — по [SECURITY.md](SECURITY.md).

Для обеих веток обязательны PR, успешный статус `checks` и разрешение всех обсуждений. Rebase-слияния отключены.

[Структура](DEVELOPMENT.md) · [Порядок выпуска](RELEASING.md).
