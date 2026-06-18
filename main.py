from searcher import search_track_links
import requests as req
import os
import re
import requests as req
from pathlib import Path

def download_mp3party(track_name: str, page_url: str, output_dir: str = "downloads", proxies: dict | None = None) -> str | None:

    match = re.search(r'(?:music|track)[/=?](\d+)', page_url)
    if not match:
        return None
    track_id = match.group(1)

    download_url = f"http://dl2.mp3party.net/download/{track_id}"

    os.makedirs(output_dir, exist_ok=True)
    safe_name = re.sub(r'[<>:"/\\|?*]', '', track_name.strip())
    safe_name = ' '.join(safe_name.split())[:100]
    file_path = Path(output_dir) / f"{safe_name}.mp3"

    counter = 1
    original_path = file_path
    while file_path.exists():
        file_path = original_path.with_stem(f"{original_path.stem}_{counter}")
        counter += 1

    try:

        resp = req.get(
            download_url,
            timeout=20,
            headers={
                'User-Agent': 'Mozilla/5.0',
                'Accept': '*/*',
            },
            stream=True,
            allow_redirects=True,
            proxies=proxies
        )
        resp.raise_for_status()

        with open(file_path, 'wb') as f:
            for chunk in resp.iter_content(chunk_size=8192):
                if chunk:
                    f.write(chunk)

        if file_path.stat().st_size < 10000:
            file_path.unlink()
            return None

        return str(file_path)

    except Exception as e:
        print(f"Ошибка: {e}")
        if file_path.exists():
            file_path.unlink()
        return None


def main():
    file_name = input("Введите название файла и скачивания: ")
    with open(file_name, 'r', encoding='utf-8') as f:
        lines = f.readlines()

        for line in lines:
            start = line.index("[FAIL]") + 6
            line = line[start:]
            query = line.strip()
            if not query:
                continue

            results = search_track_links(query)

            if not results:
                print("Трек не найден.")
                return

            best_match = results[0]
            print(f"Лучшее совпадение: {best_match['title']} (ссылка: {best_match['link']})")

            downloaded_file = download_mp3party(best_match['title'], best_match['link'], output_dir=file_name.strip('.txt'))
            if downloaded_file:
                print(f"Трек успешно скачан: {downloaded_file}")
            else:
                print("Не удалось скачать трек.")


if __name__ == "__main__":
    main()