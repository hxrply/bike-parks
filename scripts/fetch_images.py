"""One-off build script: looks up a representative photo for each park via the
Wikimedia Commons search API (freely-licensed images) and writes image/imageCredit
fields into data.json. Filters out non-photo files and results that don't share
a meaningful keyword with the park's own name/place, then retries misses once
with a simplified query. Not part of the running app - re-run manually if the
directory grows. Usage: python scripts/fetch_images.py
"""
import json
import pathlib
import re
import time
import urllib.parse
import urllib.request

BASE = pathlib.Path(__file__).resolve().parent.parent
DATA_FILE = BASE / "data.json"
UA = "BikeParkFinderBuildScript/1.0 (contact: jackharpley1@gmail.com)"
API = "https://commons.wikimedia.org/w/api.php"

PHOTO_EXTENSIONS = (".jpg", ".jpeg", ".png", ".webp")
STOPWORDS = {
    "the", "bike", "park", "bikepark", "mountain", "trail", "trails", "forest",
    "centre", "center", "and", "of", "hub", "estate", "network", "gravity",
}

# Manually verified after the automated search picked something wrong or
# nothing at all. Applied after every automated pass so a re-run can't lose
# them or reintroduce a known-bad match.
MANUAL_OVERRIDES = {
    "nevis-range": {
        "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/d/df/Finish_of_the_mountain_biking_track%2C_Nevis_Range_-_geograph.org.uk_-_3070162.jpg/960px-Finish_of_the_mountain_biking_track%2C_Nevis_Range_-_geograph.org.uk_-_3070162.jpg",
        "imageSource": "https://commons.wikimedia.org/wiki/File:Finish_of_the_mountain_biking_track,_Nevis_Range_-_geograph.org.uk_-_3070162.jpg",
        "imageCredit": "Gareth James",
    },
    "north-shore-vancouver": {
        "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/a/af/Mt_Fromme_-_Roadside_Attraction_trail_01.jpg/960px-Mt_Fromme_-_Roadside_Attraction_trail_01.jpg",
        "imageSource": "https://commons.wikimedia.org/wiki/File:Mt_Fromme_-_Roadside_Attraction_trail_01.jpg",
        "imageCredit": "Shaundd",
    },
}

# Automated search keeps landing on a wrong-but-keyword-matching photo for
# these ids (e.g. Queenstown's "Brecon Street" address matching a Wales
# photo) - block that specific bad title rather than accepting it.
BLOCKLIST_TITLES = {
    "queenstown": {"brecon"},
}


def significant_words(*texts):
    words = set()
    for text in texts:
        for w in re.findall(r"[A-Za-z']+", text):
            wl = w.lower()
            if len(wl) > 3 and wl not in STOPWORDS:
                words.add(wl)
    return words


def commons_search(query, limit=3):
    params = {
        "action": "query",
        "generator": "search",
        "gsrsearch": query,
        "gsrlimit": limit,
        "gsrnamespace": 6,
        "prop": "imageinfo",
        "iiprop": "url|extmetadata",
        "iiurlwidth": 640,
        "format": "json",
    }
    url = API + "?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=10) as resp:
        body = json.load(resp)
    pages = body.get("query", {}).get("pages", {})
    candidates = []
    for page in pages.values():
        info = page.get("imageinfo")
        if not info:
            continue
        info = info[0]
        title = page.get("title", "")
        candidates.append({"title": title, "info": info, "index": page.get("index", 99)})
    candidates.sort(key=lambda c: c["index"])
    return candidates


def pick_best(candidates, keywords, blocked_titles=()):
    for c in candidates:
        title_lower = c["title"].lower()
        if not title_lower.endswith(PHOTO_EXTENSIONS):
            continue
        if any(bad in title_lower for bad in blocked_titles):
            continue
        if not any(kw in title_lower for kw in keywords):
            continue
        meta = c["info"].get("extmetadata", {})
        artist = re.sub("<[^>]+>", "", meta.get("Artist", {}).get("value", "")).strip()
        return {
            "thumbUrl": c["info"].get("thumburl") or c["info"].get("url"),
            "pageUrl": c["info"].get("descriptionurl"),
            "artist": artist or "Wikimedia Commons",
            "title": c["title"],
        }
    return None


def try_park(park):
    region = park["address"].split(",")[-1].strip()
    place = park["address"].split(",")[0].strip()
    # Keywords are deliberately narrow (park name + the specific place, not the
    # whole region/country) so a big-region fallback query can't match an
    # unrelated photo just because it's set somewhere in the same province.
    keywords = significant_words(park["name"], place)
    if not keywords:
        keywords = {park["name"].lower()}

    queries = [
        f"{park['name']} {region}",
        f"{park['name']}",
        f"{place} mountain biking",
    ]
    blocked = BLOCKLIST_TITLES.get(park["id"], ())
    for q in queries:
        try:
            candidates = commons_search(q)
        except Exception as e:
            print(f"  ERROR on query '{q}': {e}")
            continue
        best = pick_best(candidates, keywords, blocked)
        if best:
            return best, q
        time.sleep(0.4)
    return None, None


def main():
    data = json.loads(DATA_FILE.read_text(encoding="utf-8"))
    found, missed = 0, []
    for park in data:
        if park["id"] in MANUAL_OVERRIDES:
            park.update(MANUAL_OVERRIDES[park["id"]])
            print(f"MANUAL {park['id']:26s} -> pinned override")
            found += 1
            continue
        result, used_query = try_park(park)
        if result:
            park["image"] = result["thumbUrl"]
            park["imageCredit"] = result["artist"]
            park["imageSource"] = result["pageUrl"]
            print(f"OK   {park['id']:28s} -> {result['title']}  (query: {used_query})")
            found += 1
        else:
            park.pop("image", None)
            park.pop("imageCredit", None)
            park.pop("imageSource", None)
            print(f"MISS {park['id']:28s} (no confident match)")
            missed.append(park["id"])
        time.sleep(0.4)

    DATA_FILE.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"\n{found}/{len(data)} parks got an image.")
    if missed:
        print("Missed:", ", ".join(missed))


if __name__ == "__main__":
    main()
