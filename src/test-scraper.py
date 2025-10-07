from bs4 import BeautifulSoup
import requests

def scrape_khanacademy():
    url = "https://fr.khanacademy.org/"
    r = requests.get(url)
    soup = BeautifulSoup(r.text, 'html.parser')
    resources = []
    for link in soup.find_all('a', href=True):
        if '/science/' in link['href']:
            resources.append({
                'title': link.text.strip(),
                'url': link['href']
            })
    return resources
