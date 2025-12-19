# ⚽ RPL Results Parser

**Автоматический сборщик результатов матчей Российской Премьер-Лиги**

[![Python](https://img.shields.io/badge/Python-3.9+-blue?logo=python)](https://python.org)
[![License](https://img.shields.io/badge/License-MIT-green)](LICENSE)

> Скрипт автоматически собирает результаты прошедших матчей РПЛ с спортивных сайтов и экспортирует их в удобную Excel-таблицу. Избавляет от ручного копирования данных.

## ✨ Возможности

- ✅ **Полностью автоматический сбор** всех матчей со страницы результатов
- ✅ **Парсинг названий команд и счёта** с поддержкой разных форматов
- ✅ **Экспорт в Excel** с колонками: Матч, Прогноз, Результат
- ✅ **Гибкая конфигурация** — можно легко указать любой источник данных
- ✅ **Кроссплатформенность** — работает на Windows, macOS, Linux

## 🛠 Технологии

- **Python 3.9+** — основной язык
- **BeautifulSoup4** — парсинг HTML
- **Pandas** — работа с данными и экспорт в Excel
- **Requests** — HTTP-запросы к сайтам

## 🚀 Быстрый старт

### 1. Клонирование и установка
```bash
git clone https://github.com/esdeekirill/rpl-results-parser.git
cd rpl-results-parser
pip install -r requirements.txt
