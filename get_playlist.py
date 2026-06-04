# -*- coding: utf-8 -*-
import json
import re
import urllib.request

URL = "https://www.youtube.com/playlist?list=PLyhNQLFtI2280mnQAenoWrxlfH4hnIkvW"

req = urllib.request.Request(URL, headers={
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                  "(KHTML, like Gecko) Chrome/120.0 Safari/537.36",
    "Accept-Language": "en-US,en;q=0.9",
})
html = urllib.request.urlopen(req, timeout=30).read().decode("utf-8", "ignore")

m = re.search(r"var ytInitialData = (\{.*?\});</script>", html)
if not m:
    m = re.search(r"ytInitialData\"\] = (\{.*?\});", html)

data = json.loads(m.group(1))

titles = []

def walk(obj):
    if isinstance(obj, dict):
        if "playlistVideoRenderer" in obj:
            r = obj["playlistVideoRenderer"]
            try:
                t = r["title"]["runs"][0]["text"]
            except Exception:
                t = r.get("title", {}).get("simpleText", "")
            idx = r.get("index", {}).get("simpleText", "")
            titles.append((idx, t))
        for v in obj.values():
            walk(v)
    elif isinstance(obj, list):
        for v in obj:
            walk(v)

walk(data)

print("COUNT:", len(titles))
out = [t for idx, t in titles]

with open(r"d:\Cursor\临时\playlist_titles_raw.json", "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, indent=2)

print("saved", len(out), "titles")
