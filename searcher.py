import bs4
import requests as req
import difflib

SEARCH_TEMPLATE = "https://mp3party.net/search?q={}"

def search_track_links(query):

    if not isinstance(query, str) or not query.strip():
        raise ValueError("query must be a non-empty string")

    search_url = SEARCH_TEMPLATE.format(query.strip())
    resp = req.get(search_url, timeout=20)
    resp.raise_for_status()
    html = resp.text
    soup = bs4.BeautifulSoup(html, "lxml")
    try:
        tracks = soup.find_all('a', class_='track__title')

    except:
        print(f"❌ Ошибка при парсинге HTML")
        return []

    results = []
    for i in tracks:        
        title = i.text.strip()
        link = i['href']
        if link.startswith("/"):
            link = "https://mp3party.net" + link
        score = difflib.SequenceMatcher(None, query.lower(), title.lower()).ratio()
        results.append({'title': title, 'link': link, 'score': score})

    # Sort by score descending
    results.sort(key=lambda x: x['score'], reverse=True)
    return results

'''
    resp = req.get(search_url, timeout=20)
    error = resp.raise_for_status()
    if error:   
        raise error
    
    html = resp.text
    item_blocks = re.findall(r"<item>(.*?)</item>", html, flags=re.S | re.I)
    tracks = []

    for block in item_blocks:
        span = re.search(r"<span[^>]+class=[\"']artist_name[\"'][^>]*>(.*?)</span>", block, flags=re.S | re.I)
        if not span:
            continue
        artist_text = span.group(1).strip()

        if "-" in artist_text:
            author, track_name = [x.strip() for x in artist_text.split("-", 1)]
        else:
            author = ""
            track_name = artist_text

        a = re.search(r"<a[^>]+class=[\"'][^\"']*downloadbtn[^\"']*[\"'][^>]*href=[\"']([^\"']+)[\"']", block, flags=re.S | re.I)
        if not a:
            a = re.search(r"<a[^>]+href=[\"']([^\"']+)[\"']", block, flags=re.S | re.I)

        link = a.group(1).strip() if a else ""

        if link.startswith("/"):
            link = BASE_URL + link

        tracks.append([track_name, author, link])

    return tracks[0]
'''