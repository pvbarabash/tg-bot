from datetime import datetime, timezone
import hashlib
from urllib.parse import urlencode
from bs4 import BeautifulSoup

def create_api_url(pid: str, api_key:str, category: str = None, country: str = None) -> str:
    params = {'pid': pid,
        'method': 'getRandItem',
        'format': 'html',
        'charset': 'utf-8',
        'uts': int(datetime.now(timezone.utc).timestamp()),
        'markup': 1,
        'note': 0
        }
    if category:
        params['category'] = category
    if country:
        params['country'] = country
    query = urlencode(params)
    signature = hashlib.md5((query + api_key).encode())
    url = 'http://anecdotica.ru/api?' + query + '&hash=' + signature.hexdigest()
    return url


def preparing_response(html: str) -> str:
    allowed_tags = ['a', 'b', 'code', 'em', 'i', 'pre', 's', 'strong', 'u']

    soup = BeautifulSoup(html, 'html.parser')

    for tag in soup.find_all():
        if tag.name not in allowed_tags:
            tag.unwrap()

    if str(soup).isdigit():
        return 'Извините, без анекдота. Попробуйте выбрать что-то другое.'

    return str(soup)