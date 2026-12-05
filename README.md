# MoneyTrack

Навчальний IT-проєкт: вебзастосунок для обліку особистих фінансів (дисципліна «Управління ІТ-проєктами», ЧНУ імені Юрія Федьковича).

> **Статус: базова заготовка.** Репозиторій містить лише початкову структуру Flask-застосунку. Реєстрація, вхід, фінансові операції, бюджет, графіки та звіти ще не реалізовані. Реалізація запланована на 22.02 - 26.03.2027.

## Призначення

MoneyTrack допомагає користувачу вести облік доходів і витрат, контролювати місячний бюджет і бачити, на що йдуть гроші.

## Заплановані функції

- реєстрація та вхід користувача;
- додавання, редагування й видалення доходів і витрат;
- категорії операцій;
- місячний бюджет і попередження про його перевищення;
- баланс, графіки та історія операцій;
- місячні звіти.

## Технологічний стек

- Python 3.11+, Flask
- SQLite
- HTML, CSS, JavaScript (шаблони Jinja2)
- pytest

Під час реалізації планується додати Flask-SQLAlchemy, Flask-Login і Flask-WTF.

## Структура репозиторію

```
app/__init__.py     - create_app() і тимчасова стартова сторінка
app/templates/      - шаблони (поки порожньо)
app/static/         - CSS і JavaScript (поки порожньо)
tests/test_app.py   - перевірка, що заготовка запускається
.env.example        - приклад змінних середовища
requirements.txt    - залежності
pytest.ini          - налаштування pytest
```

## Локальний запуск

macOS / Linux:

```bash
git clone https://github.com/Bohhdaan/MoneyTrack.git
cd MoneyTrack
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
flask --app app run --debug
```

Windows:

```bat
git clone https://github.com/Bohhdaan/MoneyTrack.git
cd MoneyTrack
py -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
flask --app app run --debug
```

Після запуску відкрити http://127.0.0.1:5000 - зараз там лише текст-заглушка. Тести: `pytest`.

## Документація проєкту

Вимоги, ризики, RACI, нотатки зустрічей та інструкція для розробників ведуться в Confluence (простір MoneyTrack), задачі - в Jira (проєкт MT).
