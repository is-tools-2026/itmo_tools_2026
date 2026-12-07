# Лабораторная работа № 5. Знакомство с CI/CD

Ефимов Иван, ИСУ 561398

## Цель

Настроить автоматический запуск тестов кофейни из лабораторной работы № 4 после каждого пуша и проверить работу на Ubuntu и Windows.

## Настройка workflow

Работа выполнена в ветке `main_561398` репозитория `is-tools-2026/itmo_tools_2026`. Триггер `push` задан без фильтра по веткам. Матрица создаёт два задания для одного коммита, по одному на `ubuntu-latest` и `windows-latest`. Каждое задание устанавливает Python 3.12 и зависимости из `requirements.txt`, затем выполняет два набора тестов через `unittest`. Модульные тесты из четвёртой лабораторной находятся в `Coffee/test_coffe.py`.

[Файл main.yml](../../.github/workflows/main.yml)

```yaml

name: Coffee CI

on:
  push:

permissions:
  contents: read

jobs:
  test:
    name: Tests on ${{ matrix.os }}
    runs-on: ${{ matrix.os }}

    strategy:
      fail-fast: false
      matrix:
        os: [ubuntu-latest, windows-latest]

    steps:
      - name: Download repository
        uses: actions/checkout@v6
        with:
          persist-credentials: false

      - name: Set up Python
        uses: actions/setup-python@v6
        with:
          python-version: '3.12'

      - name: Install dependencies
        run: python -m pip install -r Coffee/server-coffee/requirements.txt

      - name: Run Coffee unit tests
        working-directory: Coffee
        run: python -X utf8 -m unittest -v test_coffe.py

      - name: Run Coffee server tests
        working-directory: Coffee/server-coffee
        run: python -X utf8 -m unittest -v test_server.py
```

## Результаты запуска

GitHub Actions запустил workflow после пуша коммита `4844ac2` в `main_561398` 7 декабря 2026 года в 14:23 МСК. В запуске № 98 оба задания завершились со статусом `Success`. [Запуск № 98 в GitHub Actions](https://github.com/is-tools-2026/itmo_tools_2026/actions/runs/47809563572)

| Среда | Модульные тесты | Серверные тесты | Задание |
| --- | ---: | ---: | --- |
| Ubuntu | 26 из 26 | 16 из 16 | [Job details](https://github.com/is-tools-2026/itmo_tools_2026/actions/runs/47809563572/job/146596163211) |
| Windows | 26 из 26 | 16 из 16 | [Job details](https://github.com/is-tools-2026/itmo_tools_2026/actions/runs/47809563572/job/146596162714) |

### Вкладка Actions

![Успешные запуски после пушей в main_561398](actions.jpg)

![Запуск № 98 и успешные задания матрицы Ubuntu и Windows](run-matrix.jpg)

### Подробный лог Ubuntu

![Ubuntu, строка Ran 26 tests и статус OK](job-ubuntu.jpg)

### Подробный лог Windows

![Windows, строка Ran 26 tests и статус OK](job-windows.jpg)

## Вывод

Один пуш запускает одинаковые тесты в двух независимых заданиях. На каждом раннере прошли все 42 проверки, включая 26 модульных тестов из лабораторной № 4.
