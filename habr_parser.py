import requests
import bs4

KEYWORDS = ['дизайн', 'фото', 'web', 'python']

url = 'https://habr.com/ru/rss/all/?fl=ru'
headers = {'User-Agent': 'Mozilla/5.0'}

response = requests.get(url, headers=headers)
soup = bs4.BeautifulSoup(response.text, features='xml')

items = soup.find_all('item')

print(f'Всего страница: {len(items)}')
print('-' * 60)

for item in items:
    title = item.find('title').text.strip()
    link = item.find('link').text.strip()
    date = item.find('pubDate').text.strip()
    preview = item.find('description').text.strip().lower()

    for keyword in KEYWORDS:
        if keyword.lower() in preview or keyword.lower() in title.lower():
            print(f'{date} – {title} – {link}')
            break