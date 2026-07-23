import json
import pathlib

BASE = pathlib.Path(__file__).resolve().parent.parent
DATA_FILE = BASE / "data.json"

new_parks = [
    {
        "id": "winterberg", "name": "Bikepark Winterberg", "type": "paid", "country": "Germany",
        "address": "Winterberg, North Rhine-Westphalia", "lat": 51.1933391, "lng": 8.5334064,
        "website": "https://www.bikepark-winterberg.de/de/informationen.html",
        "description": "Germany's most-visited bike park — 18 trails over 20km, home of the iXS Dirt Masters festival and a huge slopestyle area.",
        "tags": ["lift access", "downhill", "festival"],
    },
    {
        "id": "deister", "name": "Deister", "type": "free", "country": "Germany",
        "address": "Wennigsen, near Hannover, Lower Saxony", "lat": 52.2762744, "lng": 9.5671846,
        "website": "https://www.trailforks.com/region/deister-hannover/",
        "description": "A ridge of natural forest trails 30km from Hannover, built and ridden by the local scene for decades — reachable by train from the city.",
        "tags": ["natural trails", "free access", "volunteer-maintained"],
    },
    {
        "id": "leogang", "name": "Bikepark Leogang", "type": "paid", "country": "Austria",
        "address": "Saalfelden-Leogang, Salzburg", "lat": 47.4386347, "lng": 12.759888,
        "website": "https://bikepark.saalfelden-leogang.com/en",
        "description": "Over 120km of lines across seven mountains linked by nine cable cars — one of the biggest bike regions in the Alps.",
        "tags": ["lift access", "downhill", "enduro"],
    },
    {
        "id": "hafjell", "name": "Hafjell Bike Park", "type": "paid", "country": "Norway",
        "address": "Øyer, near Lillehammer", "lat": 61.2296722, "lng": 10.5269539,
        "website": "https://www.hafjellresort.no/en/hafjell-bike-park",
        "description": "Norway's leading lift-accessed bike park — 17 trails over 25km, and host of the 2014 UCI MTB World Championships.",
        "tags": ["lift access", "downhill", "World Championships"],
    },
    {
        "id": "are-bike-park", "name": "Åre Bike Park", "type": "paid", "country": "Sweden",
        "address": "Åre, Jämtland", "lat": 63.4010888, "lng": 13.0822241,
        "website": "https://aresweden.com/en/are-bike-park/",
        "description": "Scandinavia's largest bike park, with 40 trails and lift-borne downhill regularly ranked among the world's best.",
        "tags": ["lift access", "downhill"],
    },
    {
        "id": "ruka-bike-park", "name": "Ruka Bike Park", "type": "paid", "country": "Finland",
        "address": "Kuusamo, Lapland", "lat": 66.1655532, "lng": 29.1514909,
        "website": "https://www.ruka.fi/en/cycling/ruka-bike-park",
        "description": "The most diverse bike park in northern Finland, reached by four lifts including a gondola — named Bike Park of the Year in 2023.",
        "tags": ["lift access", "downhill"],
    },
    {
        "id": "collserola", "name": "Collserola Natural Park", "type": "free", "country": "Spain",
        "address": "Barcelona, Catalonia", "lat": 41.4347985, "lng": 2.1164083,
        "website": "https://parcnaturalcollserola.cat/en/",
        "description": "8,000+ hectares of Mediterranean hill trails right on Barcelona's doorstep, free to ride on the marked path network (downhill-specific bikes are restricted).",
        "tags": ["natural trails", "free access", "urban-adjacent"],
    },
    {
        "id": "spicak", "name": "Bikepark Špičák", "type": "paid", "country": "Czech Republic",
        "address": "Železná Ruda, Plzeň Region", "lat": 49.1425615, "lng": 13.2546552,
        "website": "https://sumava.spicak.cz/en/",
        "description": "The oldest and biggest bike park in Czechia, 5km from the German border, with a skills centre and the technical Struggle downhill course.",
        "tags": ["lift access", "downhill"],
    },
    {
        "id": "kranjska-gora", "name": "Bike Park Kranjska Gora", "type": "paid", "country": "Slovenia",
        "address": "Kranjska Gora, Upper Carniola", "lat": 46.4502123, "lng": 13.8434055,
        "website": "https://kranjska-gora.si/en/activities/bike-park-kranjska-gora",
        "description": "Slovenia's original bike park, opened in 2004, with nearly 20km of trails near the Italian and Austrian borders.",
        "tags": ["lift access", "downhill"],
    },
    {
        "id": "szczyrk", "name": "Szczyrk Bike Park by Trek", "type": "paid", "country": "Poland",
        "address": "Szczyrk, Silesia", "lat": 49.7165976, "lng": 19.0254613,
        "website": "https://www.szczyrkowski.pl/en/bikes",
        "description": "One of Poland's largest bike parks — 16km of enduro trails reached by gondola or chairlift, graded blue to black.",
        "tags": ["lift access", "enduro"],
    },
    {
        "id": "ballyhoura", "name": "Ballyhoura Mountain Bike Trails", "type": "free", "country": "Ireland",
        "address": "Ardpatrick, County Limerick", "lat": 52.3412838, "lng": -8.5254819,
        "website": "https://visitballyhoura.com/explore/ballyhoura-mountain-biking",
        "description": "Ireland's largest trail network — 98km of forest road and singletrack from blue loops to the 51km black-grade Castlepook loop.",
        "tags": ["waymarked", "free access", "XC"],
    },
    {
        "id": "ticknock", "name": "Ticknock", "type": "free", "country": "Ireland",
        "address": "Dublin Mountains, County Dublin", "lat": 53.2530973, "lng": -6.2425605,
        "website": "https://www.dublinmountains.ie/recreation_sites/ticknock_mtb_trails/",
        "description": "Purpose-built red and black singletrack in the Dublin Mountains, free to ride with views over the city and bay, 30 minutes from the centre.",
        "tags": ["singletrack", "free access", "urban-adjacent"],
    },
    {
        "id": "ben-shemen", "name": "Ben Shemen Forest", "type": "free", "country": "Israel",
        "address": "Between Tel Aviv and Jerusalem, Central District", "lat": 31.9359468, "lng": 34.9597983,
        "website": "https://www.kkl-jnf.org/tourism-and-recreation/forests-and-parks/ben-shemen-forest/",
        "description": "Central Israel's biggest riding destination — around 65km of waymarked singletrack including the popular Hertzl and Anava loops.",
        "tags": ["waymarked", "free access", "singletrack"],
    },
    {
        "id": "nevados-chillan", "name": "Bike Park Nevados de Chillán", "type": "paid", "country": "Chile",
        "address": "Las Trancas, Ñuble Region", "lat": -36.9147924, "lng": -71.495698,
        "website": "https://www.nevadosdechillan.com/bike-park",
        "description": "A year-round bike park in the Chilean Andes with trails for all levels against a backdrop of volcanoes.",
        "tags": ["lift access", "downhill"],
    },
    {
        "id": "vam-berg", "name": "Bikepark VAM-berg", "type": "free", "country": "Netherlands",
        "address": "Wijster, Drenthe", "lat": 52.8148592, "lng": 6.5163531,
        "website": "https://www.mtbroutes.nl/bikepark/bikepark-vam-berg",
        "description": "A bike park built into an old landfill hill, the highest point in Drenthe — a 10km route with a rock garden, boardwalk and floating bridge, aimed mainly at younger and newer riders.",
        "tags": ["family-friendly", "free access", "north shore"],
    },
    {
        "id": "mont-sainte-anne", "name": "Mont-Sainte-Anne Bike Park", "type": "paid", "country": "Canada",
        "address": "Beaupré, Quebec", "lat": 47.043926, "lng": -70.892029,
        "website": "https://mont-sainte-anne.com/en/interactive-trail-map/",
        "description": "A World Cup and World Championship venue with 28km of downhill trails and the largest cross-country network in eastern Canada.",
        "tags": ["lift access", "downhill", "World Cup"],
    },
    {
        "id": "bentonville", "name": "Bentonville Trails (Slaughter Pen)", "type": "free", "country": "United States",
        "address": "Bentonville, Arkansas", "lat": 36.3728608, "lng": -94.208787,
        "website": "https://www.visitbentonville.com/bike/",
        "description": "An IMBA Ride Center with 80+ miles of free trails through town, anchored by the Slaughter Pen system — the heart of Northwest Arkansas's trail scene.",
        "tags": ["free access", "IMBA ride center", "urban-adjacent"],
    },
    {
        "id": "pisgah", "name": "Pisgah National Forest", "type": "free", "country": "United States",
        "address": "Pisgah Forest, North Carolina", "lat": 35.2723358, "lng": -82.7062357,
        "website": "https://www.fs.usda.gov/r08/northcarolina/recreation/pisgah-ranger-district-pisgah-national-forest",
        "description": "Old-school, technical singletrack across 500,000 acres of national forest — legendary among East Coast riders, free to ride on public land.",
        "tags": ["natural trails", "technical", "free access"],
    },
    {
        "id": "fruita-kokopelli", "name": "Fruita / Kokopelli Trails", "type": "free", "country": "United States",
        "address": "Fruita, Colorado", "lat": 39.1588826, "lng": -108.7336414,
        "website": "https://www.blm.gov/programs/recreation/mountainbike/fruitatrails",
        "description": "Scenic desert singletrack above the Colorado River on BLM land, from the beginner-friendly Rustler's Loop to more technical rides — free to ride.",
        "tags": ["desert", "free access", "BLM land"],
    },
    {
        "id": "downieville", "name": "Downieville Downhill", "type": "free", "country": "United States",
        "address": "Downieville, California", "lat": 39.5708445, "lng": -120.821192,
        "website": "https://www.discoverdownieville.com/things-to-do",
        "description": "A legendary 5,000ft, 15-mile descent through the Sierra Buttes on public trail — free to ride, with paid shuttle services available to run riders back to the top.",
        "tags": ["natural trails", "shuttle available", "free access"],
    },
]

data = json.loads(DATA_FILE.read_text(encoding="utf-8"))
existing_ids = {p["id"] for p in data}
added = [p for p in new_parks if p["id"] not in existing_ids]
data.extend(added)

DATA_FILE.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

countries = sorted(set(p["country"] for p in data))
print(f"Added {len(added)} parks. Total now: {len(data)}")
print("Free:", sum(1 for p in data if p["type"] == "free"), "Paid:", sum(1 for p in data if p["type"] == "paid"))
print(f"Countries ({len(countries)}):", ", ".join(countries))
