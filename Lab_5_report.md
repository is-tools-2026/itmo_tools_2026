# Отчёт по лабораторной работе №5  
## «Знакомство с CI/CD»

**Университет:** ИТМО  
**Дисциплина:** ИСРПО  
**Выполнил:** Хабибуллин Раян  
**ИСУ:** 561138  
**Ветка:** `main_561138`  
**Репозиторий:** [is-tools-2026/itmo_tools_2026](https://github.com/is-tools-2026/itmo_tools_2026)  
**Дата:** 3 декабря 2026 г.

---

## 1. Цель

Настроить автоматический прогон unit-тестов из лабораторной работы №4 при каждом `push`. Тесты должны запускаться параллельно на двух runner’ах GitHub Actions: `ubuntu-latest` и `windows-latest`.

---

## 2. Что сделано

1. Работа продолжена в репозитории `is-tools-2026/itmo_tools_2026`.
2. Создана и отправлена на GitHub ветка `main_561138` (на ней лежат тесты лабы №4 и workflow).
3. Workflow-файл: [`.github/workflows/main.yml`](.github/workflows/main.yml).
4. Триггер — `on: push` (любая ветка).
5. Одно задание `test` со стратегией `matrix` по операционным системам `ubuntu-latest` и `windows-latest`.
6. В задании: checkout, Python 3.12, установка Flask, запуск `test_coffe.py` и `test_server.py`.

Пуш ветки `main_561138` запустил workflow **Python Tests**, run [#71](https://github.com/is-tools-2026/itmo_tools_2026/actions/runs/46976729931). Статус: **Success**, длительность 24 с.

---

## 3. Файл workflow

```yaml
name: Python Tests

on:
  push:

jobs:
  test:
    runs-on: ${{ matrix.os }}

    strategy:
      matrix:
        os: [ubuntu-latest, windows-latest]

    steps:
      - name: Download repository
        uses: actions/checkout@v4

      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: '3.12'

      - name: Install Flask
        run: python -m pip install flask

      - name: Run Coffee tests
        run: python -X utf8 -m unittest discover -s Coffee -p "test*.py" -v

      - name: Run server tests
        run: python -X utf8 -m unittest discover -s Coffee/server-coffee -p "test*.py" -v
```

Флаг `-X utf8` нужен, чтобы вывод тестов с кириллицей не падал на Windows из-за кодировки консоли.

---

## 4. Вкладка Actions

Workflow запустился сразу после push в `main_561138`. В списке прогонов: зелёная галочка, имя **Python Tests**, событие **pushed**, коммит `282cebe`, автор `Rayan63r63kh`.

![Вкладка Actions: workflow запустился после push](lab5_screenshots/actions-tab.png)

---

## 5. Оба задания матрицы

На странице прогона видны два успешных job’а матрицы:

| Job | Runner | Результат | Время |
|-----|--------|-----------|-------|
| `test (ubuntu-latest)` | Ubuntu | Success | 8 с |
| `test (windows-latest)` | Windows | Success | 20 с |

![Оба job матрицы завершились успешно](lab5_screenshots/actions-jobs-expanded.png)

Жёлтые предупреждения в блоке Annotations — это замечание GitHub о том, что `actions/checkout@v4` и `actions/setup-python@v5` ещё объявлены под Node.js 20. На результат тестов оно не влияет: оба job’а зелёные.

---

## 6. Job details

### Ubuntu

Все шаги с галочкой, в том числе **Run Coffee tests** и **Run server tests**.

![Job details: ubuntu-latest](lab5_screenshots/job-ubuntu.png)

По логу шагов:

- `Run Coffee tests` — **Ran 81 tests in 0.006s, OK**
- `Run server tests` — **Ran 16 tests in 0.105s, OK**

### Windows

Те же шаги, тоже успешно.

![Job details: windows-latest](lab5_screenshots/job-windows.png)

По логу шагов:

- `Run Coffee tests` — **Ran 81 tests in 0.009s, OK**
- `Run server tests` — **Ran 16 tests in 0.062s, OK**

Текст внутри шага GitHub показывает только после входа в аккаунт (кнопка «Sign in to view logs»). На скриншотах job details видны оба runner’а и зелёные шаги запуска тестов. Итог `OK` сверен по логу того же прогона #71.

---

## 7. Вывод

Пайплайн на ветке `main_561138` зелёный. При push unit-тесты кофейни и сервера из лабы №4 собираются и проходят параллельно на Ubuntu и Windows: 81 + 16 тестов, падений нет.

**Что приложить к сдаче:**

1. Файл `.github/workflows/main.yml` (раздел 3 и файл в репозитории).
2. Скриншот вкладки Actions — `lab5_screenshots/actions-tab.png`.
3. Скриншот с обоими job’ами — `lab5_screenshots/actions-jobs-expanded.png`.
4. При необходимости детальные страницы job’ов — `lab5_screenshots/job-ubuntu.png` и `lab5_screenshots/job-windows.png`.
