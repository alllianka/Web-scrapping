import re
import requests
import bs4

# Ключевые слова
KEYWORDS =  ['дизайн', 'фото', 'web', 'python', 'решения', 'и']

# Компилируем регулярное выражение
pattern = re.compile(
    r'\b(?:' + '|'.join(re.escape(word) for word in KEYWORDS) + r')\b',
    re.IGNORECASE
)

# Запрос к Хабру
url = 'https://habr.com/ru/articles/'
response = requests.get(url)
response.raise_for_status()
soup = bs4.BeautifulSoup(response.text, 'lxml')

# Ищем все карточки статей
articles = soup.select('article.tm-articles-list__item')

for article in articles:
    # Заголовок и ссылка
    title_tag = article.select_one('a.tm-title__link')
    if not title_tag:
        continue

    title = title_tag.get_text(strip=True)
    link = 'https://habr.com' + title_tag['href']

    # Дата публикации
    time_tag = article.select_one('time')
    date = time_tag['datetime'].split('T')[0] if time_tag and time_tag.get('datetime') else 'Неизвестно'

    # Проверяем ключевые слова в заголовке
    if pattern.search(title):
        print(f"Заголовок: {title}")
        print(f"Ссылка: {link}")
        print(f"Дата: {date}")
        print("-" * 80)