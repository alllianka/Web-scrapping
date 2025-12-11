import bs4
import requests
import json
import re

## Определяем список ключевых слов:
KEYWORDS = ['дизайн', 'фото', 'web', 'python']
# Регулярное выражение для поиска целых слов (с экранированием)
pattern = re.compile(r'\b(?:' + '|'.join(re.escape(word) for word in KEYWORDS) + r')\b', re.IGNORECASE)

## Ваш код
response = requests.get('https://habr.com/ru/articles/')
soup = bs4.BeautifulSoup(response.text, 'lxml')
article_list = soup.select('div.article-snippet')
parsed_articles = []
for article in article_list:
    title_link = article.select('a[class = tm-title__link]')
    title = title_link[0].text
    link = 'https://habr.com' + title_link[0]['href']
    date = 'Date: ' + article.select('time')[0]['datetime'][:10]
    time = 'Time: ' + article.select('time')[0]['datetime'][11:19]
    # Проверяем ключевые слова в заголовке
    if pattern.search(title):
        print(date + " " + time)
        print(f'Title: {title}')
        print(f'Link: {link}')
        parsed_articles.append({'date' : date + ' ' + time, 'title': title, 'link': link})
# Сохранение статей в JSON файл
with open('articles.json', 'w', encoding='utf-8') as f:
    json.dump(parsed_articles, f, ensure_ascii=False, indent=4)









