"""
WanderAI - Destination Data
Curated collection of popular travel destinations with metadata.
"""

DESTINATIONS = [
    {
        "id": "tokyo",
        "coords": {"lat": 35.6762, "lng": 139.6503},
        "name": "Tokyo",
        "country": "Japan",
        "emoji": "🇯🇵",
        "region": "Asia",
        "description": "A dazzling fusion of ultramodern technology and ancient tradition. Tokyo pulses with energy from neon-lit Shibuya streets to the serene gardens of the Imperial Palace.",
        "tags": ["culture", "food", "technology", "shopping", "nightlife"],
        "best_time": "March–May (cherry blossoms) or October–November (autumn foliage)",
        "avg_budget": {"budget": 80, "mid_range": 180, "luxury": 450},
        "currency": "JPY (¥)",
        "language": "Japanese",
        "highlights": [
            "Shibuya Crossing — the world's busiest pedestrian intersection",
            "Senso-ji Temple — Tokyo's oldest and most iconic temple",
            "Tsukiji Outer Market — fresh sushi and street food paradise",
            "Akihabara — the electric town of anime, manga, and gaming",
            "Meiji Shrine — a tranquil forest oasis in the heart of the city",
            "TeamLab Borderless — immersive digital art museum",
        ],
    },
    {
        "id": "paris",
        "coords": {"lat": 48.8566, "lng": 2.3522},
        "name": "Paris",
        "country": "France",
        "emoji": "🇫🇷",
        "region": "Europe",
        "description": "The City of Light captivates with its iconic landmarks, world-class art, exquisite cuisine, and an unmistakable air of romance along the Seine.",
        "tags": ["culture", "food", "art", "romance", "history"],
        "best_time": "April–June or September–October (mild weather, fewer crowds)",
        "avg_budget": {"budget": 100, "mid_range": 220, "luxury": 550},
        "currency": "EUR (€)",
        "language": "French",
        "highlights": [
            "Eiffel Tower — the unmistakable iron symbol of Paris",
            "Louvre Museum — home to the Mona Lisa and 35,000+ artworks",
            "Montmartre — bohemian hilltop village with Sacré-Cœur Basilica",
            "Seine River Cruise — glide past Notre-Dame and historic bridges",
            "Le Marais — trendy district with galleries, cafés, and boutiques",
            "Versailles — the opulent palace of the Sun King",
        ],
    },
    {
        "id": "bali",
        "coords": {"lat": -8.4095, "lng": 115.1889},
        "name": "Bali",
        "country": "Indonesia",
        "emoji": "🇮🇩",
        "region": "Asia",
        "description": "The Island of the Gods enchants with emerald rice terraces, sacred temples perched on volcanic cliffs, and some of the world's best surf breaks.",
        "tags": ["beach", "nature", "wellness", "adventure", "culture"],
        "best_time": "April–October (dry season)",
        "avg_budget": {"budget": 40, "mid_range": 100, "luxury": 350},
        "currency": "IDR (Rp)",
        "language": "Indonesian / Balinese",
        "highlights": [
            "Tegallalang Rice Terraces — stunning emerald staircase paddies",
            "Uluwatu Temple — clifftop temple with dramatic ocean views",
            "Ubud Monkey Forest — ancient temple in a lush jungle setting",
            "Seminyak Beach — vibrant beach clubs and legendary sunsets",
            "Mount Batur Sunrise Trek — volcanic hike above the clouds",
            "Tirta Empul — sacred water purification temple",
        ],
    },
    {
        "id": "new_york",
        "coords": {"lat": 40.7128, "lng": -74.0060},
        "name": "New York City",
        "country": "United States",
        "emoji": "🇺🇸",
        "region": "North America",
        "description": "The city that never sleeps — a towering metropolis of Broadway shows, world-class museums, iconic skylines, and an unrivaled food scene from every corner of the globe.",
        "tags": ["culture", "food", "nightlife", "shopping", "art"],
        "best_time": "April–June or September–November (pleasant weather)",
        "avg_budget": {"budget": 120, "mid_range": 280, "luxury": 650},
        "currency": "USD ($)",
        "language": "English",
        "highlights": [
            "Central Park — 843 acres of green oasis in Manhattan",
            "Statue of Liberty — the iconic symbol of freedom",
            "Times Square — the blazing crossroads of the world",
            "Metropolitan Museum of Art — over 5,000 years of art",
            "Brooklyn Bridge — a walk with sweeping skyline views",
            "Broadway — legendary theater district",
        ],
    },
    {
        "id": "santorini",
        "coords": {"lat": 36.3932, "lng": 25.4615},
        "name": "Santorini",
        "country": "Greece",
        "emoji": "🇬🇷",
        "region": "Europe",
        "description": "A volcanic island jewel in the Aegean Sea, famous for its white-washed cliff villages, blue-domed churches, and sunsets that paint the sky in liquid gold.",
        "tags": ["beach", "romance", "photography", "food", "history"],
        "best_time": "May–October (warm and dry)",
        "avg_budget": {"budget": 90, "mid_range": 200, "luxury": 500},
        "currency": "EUR (€)",
        "language": "Greek",
        "highlights": [
            "Oia Sunset — the most photographed sunset in the world",
            "Fira to Oia Hike — scenic trail along the volcanic caldera rim",
            "Red Beach — dramatic red lava cliffs meeting turquoise water",
            "Akrotiri — ancient Minoan city preserved under volcanic ash",
            "Wine Tasting — unique volcanic soil wines (Assyrtiko)",
            "Blue-Domed Churches — iconic whitewashed Greek architecture",
        ],
    },
    {
        "id": "marrakech",
        "coords": {"lat": 31.6295, "lng": -7.9811},
        "name": "Marrakech",
        "country": "Morocco",
        "emoji": "🇲🇦",
        "region": "Africa",
        "description": "The Red City dazzles with its labyrinthine souks, aromatic spice markets, ornate palaces, and the hypnotic energy of Jemaa el-Fnaa square.",
        "tags": ["culture", "food", "shopping", "history", "adventure"],
        "best_time": "March–May or September–November (mild temperatures)",
        "avg_budget": {"budget": 35, "mid_range": 90, "luxury": 300},
        "currency": "MAD (د.م.)",
        "language": "Arabic / French / Berber",
        "highlights": [
            "Jemaa el-Fnaa — the vibrant heart of the medina",
            "Majorelle Garden — cobalt blue oasis designed by Yves Saint Laurent",
            "Bahia Palace — masterpiece of Moroccan and Islamic architecture",
            "Medina Souks — maze-like markets of leather, spices, and lanterns",
            "Atlas Mountains Day Trip — Berber villages and mountain passes",
            "Hammam Experience — traditional Moroccan bathhouse ritual",
        ],
    },
    {
        "id": "iceland",
        "coords": {"lat": 64.1466, "lng": -21.9426},
        "name": "Reykjavik",
        "country": "Iceland",
        "emoji": "🇮🇸",
        "region": "Europe",
        "description": "The gateway to a land of fire and ice — geysers, glaciers, volcanic black sand beaches, and the ethereal dance of the Northern Lights across Arctic skies.",
        "tags": ["nature", "adventure", "photography", "wildlife", "wellness"],
        "best_time": "June–August (midnight sun) or October–March (Northern Lights)",
        "avg_budget": {"budget": 130, "mid_range": 280, "luxury": 600},
        "currency": "ISK (kr)",
        "language": "Icelandic",
        "highlights": [
            "Northern Lights — nature's most spectacular light show",
            "Golden Circle — Þingvellir, Geysir, and Gullfoss waterfall",
            "Blue Lagoon — milky-blue geothermal spa in a lava field",
            "Jökulsárlón Glacier Lagoon — icebergs floating to the ocean",
            "Reynisfjara Black Sand Beach — dramatic basalt columns",
            "Snæfellsnes Peninsula — glaciers, lava fields, and coastal cliffs",
        ],
    },
    {
        "id": "cape_town",
        "coords": {"lat": -33.9249, "lng": 18.4241},
        "name": "Cape Town",
        "country": "South Africa",
        "emoji": "🇿🇦",
        "region": "Africa",
        "description": "Where Table Mountain meets two oceans — a city of stunning natural beauty, vibrant culture, world-class wines, and unforgettable wildlife encounters.",
        "tags": ["nature", "adventure", "food", "wildlife", "beach"],
        "best_time": "November–March (warm summer)",
        "avg_budget": {"budget": 50, "mid_range": 120, "luxury": 350},
        "currency": "ZAR (R)",
        "language": "English / Afrikaans / Xhosa",
        "highlights": [
            "Table Mountain — flat-topped icon with panoramic city views",
            "Cape of Good Hope — where the Atlantic meets the Indian Ocean",
            "Boulders Beach — swim alongside a colony of African penguins",
            "V&A Waterfront — harbor-side dining, shopping, and entertainment",
            "Stellenbosch Wine Route — world-class vineyards and tastings",
            "Robben Island — historic site of Nelson Mandela's imprisonment",
        ],
    },
    {
        "id": "kyoto",
        "coords": {"lat": 35.0116, "lng": 135.7681},
        "name": "Kyoto",
        "country": "Japan",
        "emoji": "🇯🇵",
        "region": "Asia",
        "description": "Japan's ancient imperial capital, where thousands of golden temples, bamboo groves, traditional tea houses, and geisha districts preserve a timeless elegance.",
        "tags": ["culture", "history", "nature", "food", "photography"],
        "best_time": "March–May (cherry blossoms) or November (autumn colors)",
        "avg_budget": {"budget": 70, "mid_range": 160, "luxury": 400},
        "currency": "JPY (¥)",
        "language": "Japanese",
        "highlights": [
            "Fushimi Inari Shrine — 10,000 vermillion torii gates",
            "Arashiyama Bamboo Grove — ethereal walking path through towering bamboo",
            "Kinkaku-ji — the stunning Golden Pavilion",
            "Gion District — traditional geisha quarter with wooden teahouses",
            "Nijo Castle — shogun's castle with 'nightingale' floors",
            "Philosopher's Path — cherry-tree-lined canal walk",
        ],
    },
    {
        "id": "dubai",
        "coords": {"lat": 25.2048, "lng": 55.2708},
        "name": "Dubai",
        "country": "UAE",
        "emoji": "🇦🇪",
        "region": "Middle East",
        "description": "A futuristic desert metropolis of record-breaking skyscrapers, luxury shopping, artificial islands, and thrilling desert adventures under a blazing sun.",
        "tags": ["luxury", "shopping", "adventure", "architecture", "nightlife"],
        "best_time": "November–March (cooler, pleasant weather)",
        "avg_budget": {"budget": 90, "mid_range": 250, "luxury": 700},
        "currency": "AED (د.إ)",
        "language": "Arabic / English",
        "highlights": [
            "Burj Khalifa — the world's tallest building at 828 meters",
            "Dubai Mall — one of the largest malls on Earth",
            "Palm Jumeirah — iconic artificial island shaped like a palm tree",
            "Desert Safari — dune bashing, camel rides, and Bedouin dinners",
            "Dubai Marina — glittering waterfront with yachts and skyscrapers",
            "Gold Souk — traditional market glittering with precious metals",
        ],
    },
]

# Extract all unique tags
ALL_TAGS = sorted(set(tag for dest in DESTINATIONS for tag in dest["tags"]))

# All unique regions
ALL_REGIONS = sorted(set(dest["region"] for dest in DESTINATIONS))


def get_destination_by_id(dest_id: str) -> dict | None:
    """Get a destination by its ID."""
    for dest in DESTINATIONS:
        if dest["id"] == dest_id:
            return dest
    return None


def search_destinations(query: str) -> list[dict]:
    """Search destinations by name, country, or tags."""
    query = query.lower().strip()
    if not query:
        return DESTINATIONS
    results = []
    for dest in DESTINATIONS:
        if (
            query in dest["name"].lower()
            or query in dest["country"].lower()
            or query in dest["region"].lower()
            or any(query in tag for tag in dest["tags"])
        ):
            results.append(dest)
    return results


def filter_destinations(tags: list[str] = None, region: str = None) -> list[dict]:
    """Filter destinations by tags and/or region."""
    results = DESTINATIONS
    if region and region != "All":
        results = [d for d in results if d["region"] == region]
    if tags:
        results = [d for d in results if any(t in d["tags"] for t in tags)]
    return results
