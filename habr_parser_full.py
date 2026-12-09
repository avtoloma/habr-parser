import requests
import bs4
from time import sleep

KEYWORDS = ['python', 'код', 'данных', 'разработк']

url = 'https://habr.com/ru/rss/all/?fl=ru'
response = requests.get(url)

soup = bs4.BeautifulSoup(response.text, features='xml')
items = soup.find_all('item')

print(f'Всего статей: {len(items)}')
print('-' * 60)

for item in items:
    title = item.find('title').text.strip()
    link = item.find('link').text.strip()
    date = item.find('pubDate').text.strip()

    article_response = requests.get(link)
    article_soup = bs4.BeautifulSoup(article_response.text, features='lxml')
    full_text_tag = article_soup.find('div', class_='article-formatted-body')
    full_text = full_text_tag.text.strip().lower() if full_text_tag else ''

    for keyword in KEYWORDS:
        if keyword.lower() in full_text or keyword.lower() in title.lower():
            print(f'{date} – {title} – {link}')
            break

        sleep(1) # это паузи 