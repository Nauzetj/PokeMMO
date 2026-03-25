import urllib.request
from bs4 import BeautifulSoup
import json

req = urllib.request.Request('https://www.wikidex.net/wiki/Medalla', headers={'User-Agent': 'Mozilla/5.0'})
html = urllib.request.urlopen(req).read().decode('utf-8')

soup = BeautifulSoup(html, "html.parser")
badges_data = {}

regions = ["Kanto", "Johto", "Hoenn", "Sinnoh", "Tesalia"]
current_region = None

for region in regions:
    header = soup.find(lambda tag: tag.name == "h4" and region in tag.text)
    if header:
        badges = []
        table = header.find_next("table")
        if table:
            rows = table.find_all("tr")
            for row in rows:
                img = row.find("img")
                if img and "Medalla" in img.get("alt", ""):
                    name = img.get("alt", "").replace("Medalla ", "").replace(" (Johto)", "").replace(" (Kanto)", "").strip()
                    url = img["src"]
                    if url.startswith("/"):
                        url = "https://images.wikidexcdn.net" + url
                    badges.append({"name": name, "image": url})
        badges_data[region] = badges

with open("badges.json", "w", encoding="utf-8") as f:
    json.dump(badges_data, f, ensure_ascii=False, indent=4)
