markdown
# Парсер политических партий России

Проект для парсинга списка политических партий и их документов с официального сайта Министерства юстиции РФ.

## 📋 Описание

Программа извлекает следующую информацию:
- Наименование политической партии
- Ссылку на устав или регистрационные документы
- Формирует структурированные данные в формате JSON

## 🌐 Источник данных

HTML-страница берется с официального сайта Минюста России:
[https://minjust.gov.ru/ru/pages/politicheskie-partii/](https://minjust.gov.ru/ru/pages/politicheskie-partii/)

## ⚙️ Установка зависимостей

1. Создайте виртуальное окружение (рекомендуется):
```bash
python -m venv venv
source venv/bin/activate  # для Linux/Mac
venv\Scripts\activate     # для Windows
Установите зависимости:

bash
pip install -r requirements.txt
🚀 Запуск программы
bash
python parse_parties.py
📊 Результат работы
Программа создает файл parties.json со структурой:

json
[
  {
    "name": "Название партии",
    "doc_url": "https://minjust.gov.ru/.../document.pdf"
  }
]