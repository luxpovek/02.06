"""
generate_data.py — генерация реалистичных тестовых данных
(имитирует реальный вывод scraper.py с books.toscrape.com)
"""
import csv, os, random
from config import CSV_FIELDS, SNAPSHOT_1, SNAPSHOT_2

random.seed(42)

CATEGORIES = ['Mystery', 'Historical Fiction', 'Science', 'Romance',
              'Fantasy', 'Childrens', 'Travel', 'Crime', 'Poetry', 'Nonfiction']

TITLES_1 = [
    "A Light in the Attic", "Tipping the Velvet", "Soumission", "Sharp Objects",
    "Sapiens: A Brief History", "The Requiem Red", "The Dirty Little Secrets",
    "The Coming Woman", "The Boys in the Boat", "The Black Maria",
    "Starving Hearts", "Shakespeare's Sonnets", "Set Me Free", "Scott Pilgrims",
    "Rip it Up and Start Again", "Our Band Could Be Your Life", "Olio",
    "Mesaerion: The Best Science Fiction", "Libertarianism for Beginners",
    "Its Only the Himalayas", "In Her Wake", "How Music Works",
    "Foolproof Preserving", "Forever and Forever", "Emma", "Episode",
    "Eleanor & Park", "Eating Animals", "Eating Animal", "Deep Under the Sea",
    "Decorating Your Home", "Dark Notes", "Daring Greatly", "Dangerously Alice",
    "Curious Incident of the Dog", "Carrie", "Bright Lines", "Bridget Jones",
    "Big Magic", "Between the World and Me", "Beautiful Ruins", "Becoming",
    "Bad Feminist", "Aux", "Autumn", "Awakenings", "Atlas of Cursed Places",
    "At The Existentialist Cafe", "Asylum", "As You Like It", "Atonement",
    "Arrested Development", "Armada", "Art Matters", "Aristotle and Dante",
    "Anna Karenina", "And the Mountains Echoed", "American Gods", "Alchemist",
    "Alias Grace", "Age of Miracles", "Adventures of Sherlock Holmes",
    "Across the Universe", "A Spy's Son", "A Song of Ice and Fire",
    "A Peoples History", "A Paris Apartment", "A Murder is Announced",
    "A Monster Calls", "A Kings Ransom", "A Handful of Dust",
    "A Game of Thrones", "A Farewell to Arms", "A Feast for Crows",
    "A Dance with Dragons", "A Court of Thorns", "A Clockwork Orange",
    "A Brief History of Time", "A Breath of Fresh Air",
    "500 Miles", "1984", "20th Century Ghosts", "11/22/63",
    "10 Day Green Smoothie", "When We Collided", "Where She Went",
    "What I Was", "Ways of Seeing", "War and Peace",
    "Walking the Amazon", "Waiting for Godot", "Unbroken", "Unbearable Lightness",
    "Trust Me Im Lying", "True Evil", "Treasure Island", "Travels in Hyperreality",
    "Transcription", "Tipping the Velvet 2",
]

TITLES_2 = [
    "The Midnight Library", "Project Hail Mary", "Educated", "Where the Crawdads Sing",
    "The Vanishing Half", "Anxious People", "The Invisible Life", "Piranesi",
    "Mexican Gothic", "The Four Winds", "Hamnet", "The Song of Achilles",
    "Circe", "The Night Circus", "The Goldfinch", "Commonwealth", "Homegoing",
    "Lincoln in the Bardo", "My Brilliant Friend", "Olive Kitteridge",
    "Normal People", "Conversations with Friends", "Beautiful Boy", "Shuggie Bain",
    "The Corrections", "White Teeth", "The Power", "Station Eleven",
    "A Little Life", "The Road", "No Country for Old Men", "Blood Meridian",
    "Beloved", "The Color Purple", "Their Eyes Were Watching God", "Invisible Man",
    "Native Son", "The Brief Wondrous Life", "In the Time of Butterflies",
    "Things Fall Apart", "Americanah", "Purple Hibiscus", "Half of a Yellow Sun",
    "Pachinko", "The Kite Runner", "A Thousand Splendid Suns", "The Glass Palace",
    "The White Tiger", "Q and A", "An Equal Music", "A Suitable Boy",
    "The Shadow of the Wind", "The Alchemist", "Love in the Time of Cholera",
    "One Hundred Years of Solitude", "The House of the Spirits", "Like Water for Chocolate",
    "The Tin Drum", "Perfume", "The Reader", "All Quiet on the Western Front",
    "Siddhartha", "Steppenwolf", "Demian", "Narcissus and Goldmund",
    "The Trial", "The Castle", "The Metamorphosis", "Amerika",
    "Doctor Zhivago", "The Master and Margarita", "Life and Fate",
    "The Idiot", "The Brothers Karamazov", "Crime and Punishment",
    "Dead Souls", "Oblomov", "The Cherry Orchard", "Uncle Vanya",
    "The Seagull", "Three Sisters", "War and Peace Part 2", "Resurrection",
    "Hadji Murat", "The Cossacks", "After the Ball", "Childhood Boyhood Youth",
    "Fathers and Sons", "Rudin", "On the Eve", "Home of the Gentry",
    "The Torrents of Spring", "Mumu", "Notes from Underground",
    "Poor Folk", "The Double", "The Gambler", "The Possessed",
    "The Adolescent", "Raw Youth", "A Gentle Creature",
]

def make_data(titles, snapshot_label, categories, n=100):
    rows = []
    for i, title in enumerate(titles[:n]):
        cat = categories[i % len(categories)]
        # Ценa: 10–60, с тенденцией что у высокорейтинговых книг она чуть выше
        rating = random.choices([1,2,3,4,5], weights=[5,10,25,35,25])[0]
        base_price = 10 + rating * 3 + random.uniform(-5, 15)
        price = round(max(5.0, min(60.0, base_price)), 2)
        available = random.choices([1, 0], weights=[85, 15])[0]
        rows.append({
            'title':      title,
            'price':      price,
            'rating':     rating,
            'category':   cat,
            'available':  available,
            'scraped_at': f'2026-06-0{(i%5)+1} 14:00',
        })
    return rows

data1 = make_data(TITLES_1, 'snap1', CATEGORIES)
data2 = make_data(TITLES_2, 'snap2', CATEGORIES)

for data, path in [(data1, SNAPSHOT_1), (data2, SNAPSHOT_2)]:
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=CSV_FIELDS)
        w.writeheader()
        w.writerows(data)
    print(f'Записано {len(data)} строк → {path}')
