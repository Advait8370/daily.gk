"""Collect today's headlines into data/YYYY-MM-DD.json (standard library only)."""
import html, json, re, urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta, timezone
from email.utils import parsedate_to_datetime
from pathlib import Path

FEEDS = {
    "Kerala": ["https://www.thehindu.com/news/national/kerala/feeder/default.rss"],
    "India": ["https://www.thehindu.com/news/national/feeder/default.rss"],
    "World": ["https://feeds.bbci.co.uk/news/world/rss.xml",
              "https://news.un.org/feed/subscribe/en/news/all/rss.xml"],
    "Economy": ["https://www.thehindu.com/business/Economy/feeder/default.rss"],
    "Environment": ["https://www.thehindu.com/sci-tech/energy-and-environment/feeder/default.rss"],
    "Sports": ["https://www.thehindu.com/sport/feeder/default.rss"],
    "Science": ["https://www.thehindu.com/sci-tech/science/feeder/default.rss",
                "https://feeds.bbci.co.uk/news/science_and_environment/rss.xml"],
}
PER_FEED = 8
now = datetime.now(timezone(timedelta(hours=5, minutes=30)))  # India time

def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "DailyGK/1.0 (study project)"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read()

def clean(text):
    text = re.sub(r"<[^>]+>", " ", html.unescape(text or ""))
    return " ".join(text.split())

def read_feed(url):
    out = []
    for item in ET.fromstring(get(url)).iter("item"):
        try:
            when = parsedate_to_datetime(item.findtext("pubDate"))
            if now - when > timedelta(hours=48):
                continue
        except (TypeError, ValueError):
            pass
        title, link = clean(item.findtext("title")), (item.findtext("link") or "").strip()
        if title and link.startswith("http"):
            out.append({"title": title, "summary": clean(item.findtext("description"))[:220], "link": link})
        if len(out) == PER_FEED:
            break
    return out

items, seen = [], set()
for topic, urls in FEEDS.items():
    for url in urls:
        try:
            for story in read_feed(url):
                if story["link"] not in seen:
                    seen.add(story["link"])
                    items.append({"topic": topic, **story})
        except Exception as e:
            print(f"Skipped {url}: {e}")

if not items:
    raise SystemExit("No headlines fetched; keeping the old data.")

history = []
try:
    feed = json.loads(get(f"https://api.wikimedia.org/feed/v1/wikipedia/en/onthisday/selected/{now:%m/%d}"))
    history = [{"year": e["year"], "text": e["text"]} for e in feed["selected"][:8]]
except Exception as e:
    print(f"Skipped On This Day: {e}")

data = Path("data")
data.mkdir(exist_ok=True)
day = f"{now:%Y-%m-%d}"
(data / f"{day}.json").write_text(json.dumps({"items": items, "history": history}, ensure_ascii=False, indent=1), encoding="utf-8")
days = sorted((p.stem for p in data.glob("????-??-??.json")), reverse=True)
(data / "index.json").write_text(json.dumps(days), encoding="utf-8")
print(f"Saved {len(items)} headlines for {day}")
