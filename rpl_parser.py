import requests
from bs4 import BeautifulSoup
import pandas as pd

# === КОНФИГУРАЦИЯ ===
# ВПИШИ СЮДА АДРЕС СТРАНИЦЫ С РЕЗУЛЬТАТАМИ
# Пример: "https://www.sports.ru/rfpl/results/"
RESULTS_PAGE_URL = "https://www.championat.com/football/_russiapl.html"

# === ОСНОВНАЯ ЛОГИКА ===
def fetch_page(url):
    """Загружает страницу и возвращает BeautifulSoup объект."""
    try:
        headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'}
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        return BeautifulSoup(response.text, 'html.parser')
    except Exception as e:
        print(f"❌ Ошибка загрузки страницы: {e}")
        return None

def extract_all_matches(soup):
    """
    Находит ВСЕ матчи на странице и извлекает названия команд и счёт.
    Возвращает список словарей.
    """
    all_matches = []
    
    # Ищем все ссылки, содержащие информацию о матчах
    match_links = soup.find_all('a', title=True)
    
    for link in match_links:
        title = link.get('title', '').strip()
        
        # Фильтруем только ссылки с названиями матчей РПЛ
        if not title or 'Российская Премьер-лига' not in title:
            continue
        
        # Извлекаем названия команд из title
        # Пример: "Краснодар - ЦСКА, 07.12.2025. Мир Российская Премьер-лига"
        match_part = title.split(',')[0]  # "Краснодар - ЦСКА"
        teams = match_part.split(' - ')   # ["Краснодар", "ЦСКА"]
        
        if len(teams) != 2:
            continue  # Пропускаем, если не нашли две команды
        
        home_team, away_team = teams[0].strip(), teams[1].strip()
        match_name = f"{home_team} – {away_team}"
        
        # Ищем счет внутри этой ссылки
        score_span = link.find('span', class_='stat-results__count-main')
        score = score_span.get_text(strip=True) if score_span else "Нет счёта"
        
        # Очищаем счёт от лишних пробелов
        score = ' '.join(score.split())
        
        all_matches.append({
            'Матч': match_name,
            'Прогноз': '',  # Пустая колонка для прогнозов друга
            'Результат': score
        })
    
    return all_matches

def save_to_excel(matches_list, filename="все_матчи_рпл.xlsx"):
    """Сохраняет список матчей в Excel файл."""
    if not matches_list:
        print("⚠️ На странице не найдено ни одного матча.")
        return
    
    df = pd.DataFrame(matches_list)
    df.to_excel(filename, index=False)
    print(f"✅ Файл успешно сохранён: {filename}")
    print(f"📊 Найдено матчей: {len(matches_list)}")
    
    # Красиво выводим таблицу в консоль
    print("\n" + "="*60)
    print("СОБРАННЫЕ ДАННЫЕ:")
    print("="*60)
    print(df.to_string(index=False))
    print("="*60)

def main():
    print("🔍 Начинаю автоматический сбор всех матчей РПЛ...")
    print(f"🌐 Источник: {RESULTS_PAGE_URL}")
    
    # 1. Загружаем страницу
    soup = fetch_page(RESULTS_PAGE_URL)
    if not soup:
        return
    
    # 2. Извлекаем все матчи
    print("📥 Ищу матчи на странице...")
    all_matches = extract_all_matches(soup)
    
    # 3. Сохраняем в Excel
    save_to_excel(all_matches)

if __name__ == "__main__":
    main()
