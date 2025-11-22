import requests
from bs4 import BeautifulSoup
import json
from urllib.parse import urljoin
import urllib3

# Отключаем предупреждения о SSL
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

BASE_URL = "https://minjust.gov.ru"
TARGET_URL = "https://minjust.gov.ru/ru/pages/politicheskie-partii/"


def clean_url(url: str) -> str:
    """Приводит ссылку к абсолютной и безопасной форме."""
    if not url or url.startswith('#'):
        return None
    
    # Абсолютная ссылка
    if url.startswith('/'):
        url = urljoin(BASE_URL, url)
    elif not url.startswith(('http://', 'https://')):
        url = urljoin(BASE_URL, '/' + url.lstrip('/'))
    
    # Заменяем http на https
    url = url.replace('http://', 'https://')
    
    # Убираем query-параметры (опционально)
    if '?' in url:
        url = url.split('?')[0]
    
    return url


def fetch_html():
    """Загружает HTML страницы."""
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
    }
    resp = requests.get(TARGET_URL, headers=headers, timeout=20, verify=False)
    resp.raise_for_status()
    return resp.text


def parse_parties():
    """Парсит список политических партий и их документы."""
    html = fetch_html()
    soup = BeautifulSoup(html, "html.parser")
    
    results = []
    
    # Ищем все ссылки на странице
    all_links = soup.find_all('a', href=True)
    
    for link in all_links:
        name = link.get_text().strip()
        href = link.get('href', '')
        
        # Фильтруем только названия политических партий
        is_political_party = (
            'политическая партия' in name.lower() or
            'политическая партия' in name.lower() or
            any(word in name.upper() for word in ['КПРФ', 'ЛДПР', 'РОДИНА', 'ПАРТИЯ']) or
            ('партия' in name.lower() and any(keyword in name.lower() for keyword in [
                'российск', 'демократ', 'коммунист', 'социалист', 'либерал', 'справедлив'
            ]))
        )
        
        if is_political_party and len(name) > 10 and not name.startswith('Сведения'):
            # Обрабатываем ссылку
            doc_url = clean_url(href)
            
            results.append({
                "name": name,
                "doc_url": doc_url
            })
    
    return results


def main():
    """Основная функция программы."""
    try:
        print("🔄 Начинаем парсинг политических партий...")
        data = parse_parties()
        
        print(f"✅ Найдено политических партий: {len(data)}")
        
        # Вывод в консоль
        print("\n📋 Список партий:")
        for i, party in enumerate(data, 1):
            print(f"{i}. {party['name']}")
            if party['doc_url']:
                print(f"   📄 Документ: {party['doc_url']}")
            else:
                print(f"   📄 Документ: не указан")
        
        # Сохраняем в JSON
        with open("parties.json", "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
            
        print(f"\n💾 Данные сохранены в файл: parties.json")
        
        # Статистика
        parties_with_docs = len([p for p in data if p['doc_url']])
        print(f"📊 Статистика:")
        print(f"   Всего партий: {len(data)}")
        print(f"   С документами: {parties_with_docs}")
        print(f"   Без документов: {len(data) - parties_with_docs}")
        
    except Exception as e:
        print(f"❌ Ошибка: {e}")


if __name__ == "__main__":
    main()