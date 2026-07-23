import json
import pathlib

BASE = pathlib.Path(__file__).resolve().parent.parent
DATA_FILE = BASE / "data.json"

new_parks = [
    {
        "id": "glentress-forest", "name": "Glentress Forest", "type": "free", "country": "United Kingdom",
        "address": "Peebles, Scottish Borders, Scotland", "lat": 55.645185, "lng": -3.138294,
        "website": "https://forestryandland.gov.scot/visit/destinations/glentress/bike",
        "description": "One of Scotland's original 7stanes trail centres — waymarked green through black routes plus a dedicated freeride park, with a cafe and bike hire at the base.",
        "tags": ["waymarked", "7stanes", "free access"],
    },
    {
        "id": "dalby-forest", "name": "Dalby Forest", "type": "free", "country": "United Kingdom",
        "address": "Low Dalby, Pickering, North Yorkshire", "lat": 54.280825, "lng": -0.6882939,
        "website": "https://www.forestryengland.uk/dalby-forest/cycling-and-mountain-biking-trails",
        "description": "8,000 acres of North York Moors forest with graded trails up to the demanding World Cup black route, plus a dedicated cycle hub.",
        "tags": ["waymarked", "XC", "family-friendly"],
    },
    {
        "id": "gisburn-forest", "name": "Gisburn Forest", "type": "free", "country": "United Kingdom",
        "address": "Tosside, Ribble Valley, Lancashire", "lat": 54.0029194, "lng": -2.3662105,
        "website": "https://www.forestryengland.uk/gisburn-forest-and-stocks/cycling-and-mountain-biking-trails-gisburn",
        "description": "Lancashire's largest forest, with 16km of waymarked singletrack and forest road — free to ride, with a small parking charge.",
        "tags": ["waymarked", "singletrack", "free access"],
    },
    {
        "id": "cwmcarn", "name": "Cwmcarn Forest (Twrch Trail)", "type": "free", "country": "United Kingdom",
        "address": "Crosskeys, Caerphilly, Wales", "lat": 51.6451336, "lng": -3.0873085,
        "website": "https://www.cwmcarnforest.co.uk/en/activities/mountain-biking-at-cwmcarn/",
        "description": "Home of the legendary Twrch Trail — 15.5km of red-graded singletrack through the Ebbw valley with views over the Bristol Channel.",
        "tags": ["singletrack", "red trail", "free access"],
    },
    {
        "id": "nant-yr-arian", "name": "Bwlch Nant yr Arian", "type": "free", "country": "United Kingdom",
        "address": "Aberystwyth, Ceredigion, Wales", "lat": 52.4152253, "lng": -3.885717,
        "website": "https://naturalresources.wales/bwlchnantyrarian",
        "description": "Natural Resources Wales trail centre with graded routes up to the challenging black Syfydrin trail, overlooking a red kite feeding station.",
        "tags": ["waymarked", "red kites", "free access"],
    },
    {
        "id": "hamsterley-forest", "name": "Hamsterley Forest", "type": "free", "country": "United Kingdom",
        "address": "Bishop Auckland, County Durham", "lat": 54.6586053, "lng": -1.9508921,
        "website": "https://www.forestryengland.uk/hamsterley-forest/cycling-and-mountain-biking-trails-hamsterley-forest",
        "description": "40 miles of waymarked trails through 2,000 hectares of forest, including a skills loop and a separate downhill area.",
        "tags": ["waymarked", "XC", "skills area"],
    },
    {
        "id": "grizedale-forest", "name": "Grizedale Forest", "type": "free", "country": "United Kingdom",
        "address": "Hawkshead, Lake District, Cumbria", "lat": 54.3455063, "lng": -3.0383428,
        "website": "https://www.forestryengland.uk/grizedale/cycling-and-mountain-biking-trails-grizedale",
        "description": "Lake District trail centre known for the technical North Face and Black trails, with sweeping views over Coniston Water.",
        "tags": ["singletrack", "technical", "free access"],
    },
    {
        "id": "sherwood-pines", "name": "Sherwood Pines", "type": "free", "country": "United Kingdom",
        "address": "Nottinghamshire", "lat": 53.1682004, "lng": -1.0815876,
        "website": "https://www.forestryengland.uk/sherwood-pines/cycling-and-mountain-biking-trails-sherwood-pines",
        "description": "The largest publicly accessible forest in the East Midlands, with graded trails from an easy family loop up to red singletrack and a small bike park.",
        "tags": ["family-friendly", "waymarked", "free access"],
    },
    {
        "id": "ashton-court", "name": "Ashton Court Estate", "type": "free", "country": "United Kingdom",
        "address": "Bristol", "lat": 51.453025, "lng": -2.639941,
        "website": "https://www.bristol.gov.uk/residents/museums-parks-sports-and-culture/sports-and-fitness/mountain-biking",
        "description": "Bristol's local riding spot — the Nova and Super Nova purpose-built trails are free to ride, all year round, minutes from the city centre.",
        "tags": ["urban", "free access", "all abilities"],
    },
    {
        "id": "whakarewarewa", "name": "Whakarewarewa Forest (The Redwoods)", "type": "free", "country": "New Zealand",
        "address": "Rotorua", "lat": -38.1961025, "lng": 176.2854193,
        "website": "https://redwoods.co.nz/bike/",
        "description": "150km+ of purpose-built trails through towering redwoods, free to ride, right on the edge of Rotorua — one of the world's great free trail networks.",
        "tags": ["natural trails", "free access", "huge network"],
    },
    {
        "id": "north-shore-vancouver", "name": "North Shore (Mt Fromme & Mt Seymour)", "type": "free", "country": "Canada",
        "address": "North Vancouver, British Columbia", "lat": 49.3832479, "lng": -123.0559488,
        "website": "https://nsmba.ca/trails/",
        "description": "The birthplace of North Shore-style riding — legendary technical singletrack and wooden ladder bridges through the forest, maintained by NSMBA volunteers.",
        "tags": ["natural trails", "technical", "volunteer-maintained"],
    },
    {
        "id": "moab", "name": "Moab Trails (Navajo Rocks & Klondike Bluffs)", "type": "free", "country": "United States",
        "address": "Moab, Utah", "lat": 38.5738096, "lng": -109.546214,
        "website": "https://www.moabmba.com/trails",
        "description": "World-famous slickrock and desert singletrack across BLM land — Navajo Rocks and Klondike Bluffs are free to ride, with just a small trailhead parking fee.",
        "tags": ["slickrock", "desert", "free access"],
    },
]

data = json.loads(DATA_FILE.read_text(encoding="utf-8"))
existing_ids = {p["id"] for p in data}
added = [p for p in new_parks if p["id"] not in existing_ids]
data.extend(added)

DATA_FILE.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

print(f"Added {len(added)} parks. Total now: {len(data)}")
print("Free:", sum(1 for p in data if p["type"] == "free"), "Paid:", sum(1 for p in data if p["type"] == "paid"))
