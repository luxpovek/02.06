# scraper.py — HTTP-запрос, парсинг HTML, сохранение в CSV
import requests
import time
import csv
from datetime import datetime
from bs4 import BeautifulSoup
from config import HEADERS, REQUEST_DELAY, TIMEOUT, CSV_FIELDS

# Словарь для перевода текстового рейтинга в число
RATING_MAP = {'One': 1, 'Two': 2, 'Three': 3, 'Four': 4, 'Five': 5}


def fetch_page(url: str) -> BeautifulSoup | None:
    """
    Отправить GET-запрос на url и вернуть объект BeautifulSoup.
    Обрабатывает HTTP-ошибки, проблемы соединения и таймаут.
    Возвращает None при любой ошибке.
    """
    try:
        print(f'[→] GET {url}')
        response = requests.get(url, headers=HEADERS, timeout=TIMEOUT)
        response.raise_for_status()           # исключение при 4xx / 5xx
        print(f'[✓] HTTP {response.status_code}, размер: {len(response.text)} символов')
        time.sleep(REQUEST_DELAY)             # пауза между запросами
        return BeautifulSoup(response.text, 'lxml')
    except requests.exceptions.HTTPError as e:
        print(f'[✗] HTTP ошибка: {e}')
    except requests.exceptions.ConnectionError:
        print(f'[✗] Нет соединения с {url}')
    except requests.exceptions.Timeout:
        print(f'[✗] Таймаут запроса ({TIMEOUT}с)')
    return None


def parse_items(soup: BeautifulSoup) -> list[dict]:
    """
    Извлечь данные о книгах из HTML-дерева одной страницы каталога.
    Парсит: title, price, rating, category (из breadcrumb), available.
    Возвращает список словарей.
    """
    items = []
    scraped_at = datetime.now().strftime('%Y-%m-%d %H:%M')

    # Категория страницы — из хлебных крошек (breadcrumb)
    breadcrumb = soup.select('ul.breadcrumb li')
    category = breadcrumb[-2].get_text(strip=True) if len(breadcrumb) >= 2 else 'General'

    books = soup.find_all('article', class_='product_pod')
    print(f'[i] Найдено книг на странице: {len(books)}')

    for book in books:
        try:
            # Название
            title = book.find('h3').find('a')['title']

            # Цена — убираем символ £ и конвертируем в float
            price_text = book.find('p', class_='price_color').get_text(strip=True)
            price = float(price_text.replace('£', '').replace('Â', '').strip())

            # Рейтинг — текстовый класс (One/Two/Three/Four/Five) → число
            rating_tag = book.find('p', class_='star-rating')
            rating_word = rating_tag['class'][1] if rating_tag else 'One'
            rating = RATING_MAP.get(rating_word, 0)

            # Наличие
            avail_text = book.find('p', class_='instock').get_text(strip=True)
            available = 1 if 'In stock' in avail_text else 0

            items.append({
                'title':      title,
                'price':      price,
                'rating':     rating,
                'category':   category,
                'available':  available,
                'scraped_at': scraped_at,
            })
        except Exception as e:
            print(f'[!] Ошибка при парсинге книги: {e}')
            continue

    return items


def save_to_csv(items: list[dict], filepath: str) -> None:
    """
    Сохранить список словарей в CSV-файл с заголовком.
    Аргументы:
        items    — список словарей с ключами из CSV_FIELDS
        filepath — путь к выходному файлу
    """
    if not items:
        print('[!] Нет данных для сохранения')
        return
    with open(filepath, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=CSV_FIELDS)
        writer.writeheader()
        writer.writerows(items)
    print(f'[✓] Сохранено {len(items)} записей → {filepath}')


def run_scraper(pages: list[str], output_path: str) -> list[dict]:
    """
    Главная функция: обойти список страниц, собрать данные, сохранить CSV.
    Аргументы:
        pages       — список URL для скрапинга
        output_path — путь к выходному CSV
    Возвращает список всех собранных словарей.
    """
    all_items = []
    for url in pages:
        soup = fetch_page(url)
        if soup is None:
            continue
        items = parse_items(soup)
        all_items.extend(items)
    save_to_csv(all_items, output_path)
    return all_items


if __name__ == '__main__':
    from config import SNAPSHOT_1_PAGES, SNAPSHOT_1
    data = run_scraper(SNAPSHOT_1_PAGES, SNAPSHOT_1)
    print(f'\nИтого собрано: {len(data)} книг')
    for row in data[:3]:
        print(row)
