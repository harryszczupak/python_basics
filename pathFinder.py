import requests
from concurrent.futures import ThreadPoolExecutor

wordlist_path = 'wordlist.txt'
value = input("Enter a web path: ")
target = f"https://{value}"

def check_path(path):
    path = path.strip()

    if not path:
        return

    url = f"{target.rstrip('/')}/{path.lstrip('/')}"
    try:

        headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}
        r = requests.get(url, timeout=3,headers=headers)
        print(f"TEST: {url} → {r.status_code}")
        if r.status_code != 404:
            print(f"[FOUND] {url} ({r.status_code})")
    except:
        pass

with open(wordlist_path, "r") as f:
    words = f.readlines()

with ThreadPoolExecutor(max_workers=20) as executor:
    executor.map(check_path, words)
