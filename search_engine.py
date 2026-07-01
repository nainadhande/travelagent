import requests
import random
import hashlib
from hotel_database import HOTELS

# Pre-defined city details for popular fallbacks to make them extra realistic
CITY_DETAILS = {
    "rome": {
        "attractions": ["Colosseum", "Trevi Fountain", "Vatican Museums", "Pantheon", "Piazza Navona"],
        "hotel_prefixes": ["Hotel", "Residenza", "Villa", "Palazzo", "Albergo"],
        "hotel_names": ["Colosseo Luxury", "Trevi Palace", "Borghese Gardens", "Tiber Boutique", "Vaticano Suites", "Trastevere Inn"],
        "image_keywords": ["rome-hotel", "italian-villa", "rome-italy", "europe-hotel"]
    },
    "sydney": {
        "attractions": ["Sydney Opera House", "Darling Harbour", "Bondi Beach", "Sydney Harbour Bridge", "Circular Quay"],
        "hotel_prefixes": ["The", "Harbour", "Bondi", "Opera"],
        "hotel_names": ["Harbour View Suite", "Opera Vista Lodge", "Bondi Beachfront Resort", "Circular Quay Inn", "Darling Premium", "Hyde Park Boutique"],
        "image_keywords": ["sydney-hotel", "australia-hotel", "beach-resort", "luxury-room"]
    },
    "mumbai": {
        "attractions": ["Gateway of India", "Marine Drive", "Juhu Beach", "Colaba Causeway", "Bandra-Worli Sea Link"],
        "hotel_prefixes": ["The", "Gateway", "Marine", "Taj", "Grand"],
        "hotel_names": ["Marine Drive Palace", "Colaba Heritage Inn", "Juhu Beach Resort", "Bandra Heights", "Grand Regent Mumbai", "Seaside Vista"],
        "image_keywords": ["mumbai-hotel", "india-hotel", "taj-hotel", "luxury-hotel"]
    },
    "barcelona": {
        "attractions": ["La Sagrada Familia", "Park Güell", "La Rambla", "Gothic Quarter", "Barceloneta Beach"],
        "hotel_prefixes": ["Hotel", "Casa", "Ramblas", "Catalonia"],
        "hotel_names": ["Sagrada View Casa", "Ramblas Boutique", "Gothic Quarter Suites", "Barceloneta Beach Resort", "Gaudi Premium Lodge", "Passeig de Gracia Inn"],
        "image_keywords": ["barcelona-hotel", "spain-hotel", "boutique-hotel", "stylish-room"]
    }
}

# General stock image library for fallback hotels
FALLBACK_IMAGES = [
    "https://images.unsplash.com/photo-1566073771259-6a8506099945?auto=format&fit=crop&w=800&q=80",
    "https://images.unsplash.com/photo-1520250497591-112f2f40a3f4?auto=format&fit=crop&w=800&q=80",
    "https://images.unsplash.com/photo-1540555700478-4be289fbecef?auto=format&fit=crop&w=800&q=80",
    "https://images.unsplash.com/photo-1582719508461-905c673771fd?auto=format&fit=crop&w=800&q=80",
    "https://images.unsplash.com/photo-1568495248636-6432b97bd949?auto=format&fit=crop&w=800&q=80",
    "https://images.unsplash.com/photo-1571896349842-33c89424de2d?auto=format&fit=crop&w=800&q=80",
    "https://images.unsplash.com/photo-1618773928121-c32242e63f39?auto=format&fit=crop&w=800&q=80",
    "https://images.unsplash.com/photo-1596394516093-501ba68a0ba6?auto=format&fit=crop&w=800&q=80"
]

def geocode_city(city_name):
    """
    Geocodes a city using OpenStreetMap's free Nominatim API.
    Returns (lat, lon) or default coordinates if not found / offline.
    """
    url = f"https://nominatim.openstreetmap.org/search?q={requests.utils.quote(city_name)}&format=json&limit=1"
    headers = {
        'User-Agent': 'TravelAgentStreamlitApp/1.0 (contact@travelagentstreamlit.com)'
    }
    try:
        response = requests.get(url, headers=headers, timeout=5)
        if response.status_code == 200:
            data = response.json()
            if data:
                lat = float(data[0]['lat'])
                lon = float(data[0]['lon'])
                return lat, lon
    except Exception as e:
        print(f"Geocoding error for {city_name}: {e}")
    
    # Defaults in case of failures (uses coordinates roughly near Europe center)
    return 41.9028, 12.4964  # Rome coordinates as default

def search_hotels_for_city(city_name):
    """
    Searches or generates a set of 6 beautiful, highly detailed hotel listings 
    for ANY city in the world. Utilizes deterministic seeding based on city name 
    to ensure consistent, realistic results.
    """
    city_clean = city_name.strip()
    city_lower = city_clean.lower()
    
    # Check if we have this city in our static database first
    local_matches = [h for h in HOTELS if h['city'].lower() == city_lower]
    if local_matches:
        return local_matches

    # Otherwise, perform dynamic hotel generation with real geocoding coordinates!
    lat, lon = geocode_city(city_clean)
    
    # Setup deterministic random seed based on city name hash
    hash_object = hashlib.md5(city_lower.encode())
    seed = int(hash_object.hexdigest(), 16) % 1000000
    rng = random.Random(seed)
    
    # Get city-specific templates or use generic fallbacks
    details = CITY_DETAILS.get(city_lower, {
        "attractions": ["City Center", "Central Station", "Historic Old Town", "Cathedral Square", "Riverside Promenade"],
        "hotel_prefixes": ["Hotel", "Grand", "Boutique", "The", "Resort"],
        "hotel_names": ["Grand Plaza", "Royal Palace", "Riverside Vista", "Old Town Lodge", "Boutique Central", "Seaside Retreat"],
        "image_keywords": ["hotel", "room", "luxury"]
    })
    
    generated_hotels = []
    amenities_pool = ["Wi-Fi", "Pool", "Gym", "Spa", "Restaurant", "AC", "Bar", "Free Breakfast", "Parking", "Pet Friendly"]
    bed_sizes = ["Single", "Double", "Queen", "King"]
    
    # Create 6 realistic hotels
    for i in range(6):
        hotel_id = seed + i
        name = details["hotel_names"][i % len(details["hotel_names"])]
        # Mix name prefixes
        prefix = details["hotel_prefixes"][rng.randint(0, len(details["hotel_prefixes"])-1)]
        if prefix != "The" and prefix not in name:
            full_name = f"{prefix} {name}"
        else:
            full_name = name if name.startswith("The") else f"The {name}"
            
        # Determine price based on stars
        stars = rng.choice([3.0, 3.5, 4.0, 4.5, 5.0])
        base_price = int(stars * rng.randint(40, 80))
        # Add random modifier
        price = max(45, base_price + rng.randint(-15, 25))
        
        # Calculate random offset from city center (between 0.2 and 8.0 km)
        distance = round(rng.uniform(0.2, 8.0), 1)
        
        # Calculate geocoordinates based on center lat/lon
        # Approx 1 km = 0.009 degrees lat/lon offset
        lat_offset = rng.uniform(-0.04, 0.04)
        lon_offset = rng.uniform(-0.04, 0.04)
        h_lat = lat + lat_offset
        h_lon = lon + lon_offset
        
        # Random amenities (3 to 7 items)
        k = rng.randint(3, 7)
        amenities = rng.sample(amenities_pool, k)
        if "Wi-Fi" not in amenities:
            amenities.append("Wi-Fi")  # almost all have Wi-Fi
            
        # Bed size
        bed = bed_sizes[rng.randint(0, len(bed_sizes)-1)]
        
        # Attraction vicinity
        attraction = rng.choice(details["attractions"])
        vicinity = f"Near {attraction}, {city_clean}"
        
        # Assign stock image
        image_url = FALLBACK_IMAGES[i % len(FALLBACK_IMAGES)]
        
        generated_hotels.append({
            "id": hotel_id,
            "name": full_name,
            "city": city_clean,
            "price_per_night": price,
            "distance_from_center": distance,
            "star_rating": stars,
            "amenities": amenities,
            "bed_size": bed,
            "vicinity": vicinity,
            "latitude": h_lat,
            "longitude": h_lon,
            "image_url": image_url
        })
        
    return generated_hotels
