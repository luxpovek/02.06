# config.py — настройки проекта «Анализ книжного каталога»
import os

# ── Источник данных ──────────────────────────────────────────
SOURCE_NAME = 'Books to Scrape'
BASE_URL    = 'https://books.toscrape.com/catalogue/'

# Срез 1 — все книги (страницы 1-5)
SNAPSHOT_1_PAGES = [
    'https://books.toscrape.com/catalogue/page-{}.html'.format(i)
    for i in range(1, 6)
]
# Срез 2 — страницы 6-10 (другой сегмент каталога)
SNAPSHOT_2_PAGES = [
    'https://books.toscrape.com/catalogue/page-{}.html'.format(i)
    for i in range(6, 11)
]

# ── Пути к файлам ────────────────────────────────────────────
BASE_DIR   = os.path.dirname(__file__)
DATA_DIR   = os.path.join(BASE_DIR, 'data')
OUTPUT_DIR = os.path.join(BASE_DIR, 'output')
SNAPSHOT_1 = os.path.join(DATA_DIR, 'snapshot_1.csv')
SNAPSHOT_2 = os.path.join(DATA_DIR, 'snapshot_2.csv')

# ── HTTP-настройки ───────────────────────────────────────────
HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) '
                  'AppleWebKit/537.36 Chrome/120.0 Safari/537.36'
}
REQUEST_DELAY = 1.0   # секунд между запросами
TIMEOUT       = 15    # таймаут запроса в секундах

# ── Поля CSV ─────────────────────────────────────────────────
CSV_FIELDS = ['title', 'price', 'rating', 'category', 'available', 'scraped_at']

os.makedirs(DATA_DIR,   exist_ok=True)
os.makedirs(OUTPUT_DIR, exist_ok=True)
