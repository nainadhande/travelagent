# Rich Hotel Database for the AI Travel Agent App

HOTELS = [
    # --- PARIS ---
    {
        "id": 101,
        "name": "The Ritz Paris",
        "city": "Paris",
        "price_per_night": 850,
        "distance_from_center": 0.5,
        "star_rating": 5.0,
        "amenities": ["Wi-Fi", "Pool", "Gym", "Spa", "Restaurant", "AC", "Bar", "Free Breakfast", "Parking"],
        "bed_size": "King",
        "vicinity": "Place Vendôme, Near Louvre Museum",
        "latitude": 48.8674,
        "longitude": 2.3294,
        "image_url": "https://images.unsplash.com/photo-1540555700478-4be289fbecef?auto=format&fit=crop&w=800&q=80"
    },
    {
        "id": 102,
        "name": "Hotel Regina Louvre",
        "city": "Paris",
        "price_per_night": 320,
        "distance_from_center": 0.8,
        "star_rating": 4.5,
        "amenities": ["Wi-Fi", "Gym", "Restaurant", "AC", "Bar", "Pet Friendly"],
        "bed_size": "Queen",
        "vicinity": "Rue de Rivoli, Near Louvre Museum",
        "latitude": 48.8631,
        "longitude": 2.3315,
        "image_url": "https://images.unsplash.com/photo-1566073771259-6a8506099945?auto=format&fit=crop&w=800&q=80"
    },
    {
        "id": 103,
        "name": "Hôtel Eiffel Seine",
        "city": "Paris",
        "price_per_night": 180,
        "distance_from_center": 3.2,
        "star_rating": 3.5,
        "amenities": ["Wi-Fi", "AC", "Bar", "Free Breakfast"],
        "bed_size": "Double",
        "vicinity": "Front de Seine, Close to Eiffel Tower",
        "latitude": 48.8548,
        "longitude": 2.2891,
        "image_url": "https://images.unsplash.com/photo-1520250497591-112f2f40a3f4?auto=format&fit=crop&w=800&q=80"
    },
    {
        "id": 104,
        "name": "Generator Paris Hostel",
        "city": "Paris",
        "price_per_night": 65,
        "distance_from_center": 4.5,
        "star_rating": 2.0,
        "amenities": ["Wi-Fi", "Bar", "Laundry Service"],
        "bed_size": "Single",
        "vicinity": "10th Arrondissement, Near Canal Saint-Martin",
        "latitude": 48.8786,
        "longitude": 2.3705,
        "image_url": "https://images.unsplash.com/photo-1551882547-ff40c63fe5fa?auto=format&fit=crop&w=800&q=80"
    },
    {
        "id": 105,
        "name": "Le Bristol Paris",
        "city": "Paris",
        "price_per_night": 950,
        "distance_from_center": 1.5,
        "star_rating": 5.0,
        "amenities": ["Wi-Fi", "Pool", "Gym", "Spa", "Restaurant", "AC", "Bar", "Pet Friendly", "Parking"],
        "bed_size": "King",
        "vicinity": "Rue du Faubourg Saint-Honoré, Near Champs-Élysées",
        "latitude": 48.8718,
        "longitude": 2.3149,
        "image_url": "https://images.unsplash.com/photo-1618773928121-c32242e63f39?auto=format&fit=crop&w=800&q=80"
    },

    # --- NEW YORK ---
    {
        "id": 201,
        "name": "The Plaza Hotel",
        "city": "New York",
        "price_per_night": 890,
        "distance_from_center": 0.2,
        "star_rating": 5.0,
        "amenities": ["Wi-Fi", "Gym", "Spa", "Restaurant", "AC", "Bar", "Pet Friendly", "Parking"],
        "bed_size": "King",
        "vicinity": "5th Avenue & Central Park South, Midtown",
        "latitude": 40.7644,
        "longitude": -73.9744,
        "image_url": "https://images.unsplash.com/photo-1542314831-068cd1dbfeeb?auto=format&fit=crop&w=800&q=80"
    },
    {
        "id": 202,
        "name": "Arlo Nomad",
        "city": "New York",
        "price_per_night": 220,
        "distance_from_center": 1.4,
        "star_rating": 4.0,
        "amenities": ["Wi-Fi", "Gym", "Restaurant", "AC", "Bar"],
        "bed_size": "Queen",
        "vicinity": "31st Street, Midtown, Near Empire State Building",
        "latitude": 40.7466,
        "longitude": -73.9852,
        "image_url": "https://images.unsplash.com/photo-1596394516093-501ba68a0ba6?auto=format&fit=crop&w=800&q=80"
    },
    {
        "id": 203,
        "name": "Pod 39 Hotel",
        "city": "New York",
        "price_per_night": 130,
        "distance_from_center": 2.0,
        "star_rating": 3.0,
        "amenities": ["Wi-Fi", "AC", "Bar", "Restaurant"],
        "bed_size": "Double",
        "vicinity": "Murray Hill, Close to Grand Central Terminal",
        "latitude": 40.7494,
        "longitude": -73.9772,
        "image_url": "https://images.unsplash.com/photo-1445019980597-93fa8acb246c?auto=format&fit=crop&w=800&q=80"
    },
    {
        "id": 204,
        "name": "West Side YMCA",
        "city": "New York",
        "price_per_night": 75,
        "distance_from_center": 1.8,
        "star_rating": 2.0,
        "amenities": ["Wi-Fi", "Pool", "Gym", "AC"],
        "bed_size": "Single",
        "vicinity": "Upper West Side, Near Central Park",
        "latitude": 40.7725,
        "longitude": -73.9806,
        "image_url": "https://images.unsplash.com/photo-1517840901100-8179e982acb7?auto=format&fit=crop&w=800&q=80"
    },
    {
        "id": 205,
        "name": "1 Hotel Central Park",
        "city": "New York",
        "price_per_night": 490,
        "distance_from_center": 0.6,
        "star_rating": 4.8,
        "amenities": ["Wi-Fi", "Gym", "Restaurant", "AC", "Bar", "Pet Friendly", "Parking"],
        "bed_size": "King",
        "vicinity": "58th Street, Near Central Park & MoMA",
        "latitude": 40.7640,
        "longitude": -73.9760,
        "image_url": "https://images.unsplash.com/photo-1582719508461-905c673771fd?auto=format&fit=crop&w=800&q=80"
    },

    # --- GOA ---
    {
        "id": 301,
        "name": "Taj Exotica Resort & Spa",
        "city": "Goa",
        "price_per_night": 350,
        "distance_from_center": 22.0,
        "star_rating": 5.0,
        "amenities": ["Wi-Fi", "Pool", "Gym", "Spa", "Restaurant", "AC", "Bar", "Free Breakfast", "Parking", "Pet Friendly"],
        "bed_size": "King",
        "vicinity": "Benaulim Beach, South Goa",
        "latitude": 15.2449,
        "longitude": 73.9213,
        "image_url": "https://images.unsplash.com/photo-1571896349842-33c89424de2d?auto=format&fit=crop&w=800&q=80"
    },
    {
        "id": 302,
        "name": "Cidade de Goa",
        "city": "Goa",
        "price_per_night": 160,
        "distance_from_center": 6.0,
        "star_rating": 4.5,
        "amenities": ["Wi-Fi", "Pool", "Gym", "Spa", "Restaurant", "AC", "Bar", "Free Breakfast", "Parking"],
        "bed_size": "Queen",
        "vicinity": "Vainguinim Beach, Near Panaji City",
        "latitude": 15.4578,
        "longitude": 73.8122,
        "image_url": "https://images.unsplash.com/photo-1546964124-0cce460f38ef?auto=format&fit=crop&w=800&q=80"
    },
    {
        "id": 303,
        "name": "Goan Heritage Hotel",
        "city": "Goa",
        "price_per_night": 90,
        "distance_from_center": 11.5,
        "star_rating": 3.5,
        "amenities": ["Wi-Fi", "Pool", "Restaurant", "AC", "Bar", "Parking"],
        "bed_size": "Double",
        "vicinity": "Calangute Beach, North Goa",
        "latitude": 15.5414,
        "longitude": 73.7573,
        "image_url": "https://images.unsplash.com/photo-1606046604972-77cc76aee944?auto=format&fit=crop&w=800&q=80"
    },
    {
        "id": 304,
        "name": "Happy Panda Hostel",
        "city": "Goa",
        "price_per_night": 25,
        "distance_from_center": 16.0,
        "star_rating": 2.0,
        "amenities": ["Wi-Fi", "Bar", "Pet Friendly"],
        "bed_size": "Single",
        "vicinity": "Arambol Beach, North Goa",
        "latitude": 15.6845,
        "longitude": 73.7042,
        "image_url": "https://images.unsplash.com/photo-1555854877-bab0e564b8d5?auto=format&fit=crop&w=800&q=80"
    },

    # --- TOKYO ---
    {
        "id": 401,
        "name": "Park Hyatt Tokyo",
        "city": "Tokyo",
        "price_per_night": 680,
        "distance_from_center": 1.2,
        "star_rating": 5.0,
        "amenities": ["Wi-Fi", "Pool", "Gym", "Spa", "Restaurant", "AC", "Bar", "Parking"],
        "bed_size": "King",
        "vicinity": "Nishi-Shinjuku, Close to Shinjuku Station",
        "latitude": 35.6856,
        "longitude": 139.6910,
        "image_url": "https://images.unsplash.com/photo-1590490360182-c33d57733427?auto=format&fit=crop&w=800&q=80"
    },
    {
        "id": 402,
        "name": "Shibuya Stream Excel Hotel",
        "city": "Tokyo",
        "price_per_night": 280,
        "distance_from_center": 3.5,
        "star_rating": 4.0,
        "amenities": ["Wi-Fi", "Gym", "Restaurant", "AC", "Bar"],
        "bed_size": "Queen",
        "vicinity": "Shibuya Crossing Area, Near Subway",
        "latitude": 35.6580,
        "longitude": 139.7016,
        "image_url": "https://images.unsplash.com/photo-1611891487122-207579d67d98?auto=format&fit=crop&w=800&q=80"
    },
    {
        "id": 403,
        "name": "Hotel Villa Fontaine Tokyo-Shiodome",
        "city": "Tokyo",
        "price_per_night": 140,
        "distance_from_center": 4.8,
        "star_rating": 3.5,
        "amenities": ["Wi-Fi", "Gym", "AC", "Free Breakfast"],
        "bed_size": "Double",
        "vicinity": "Shiodome District, Near Ginza",
        "latitude": 35.6625,
        "longitude": 139.7610,
        "image_url": "https://images.unsplash.com/photo-1505691938895-1758d7feb511?auto=format&fit=crop&w=800&q=80"
    },
    {
        "id": 404,
        "name": "Capsule Hotel Anshin Oyado Shinjuku",
        "city": "Tokyo",
        "price_per_night": 55,
        "distance_from_center": 1.5,
        "star_rating": 2.0,
        "amenities": ["Wi-Fi", "Spa", "AC"],
        "bed_size": "Single",
        "vicinity": "Shinjuku East, Near Subway",
        "latitude": 35.6900,
        "longitude": 139.7030,
        "image_url": "https://images.unsplash.com/photo-1563911302283-d2bc1d9ab262?auto=format&fit=crop&w=800&q=80"
    },

    # --- LONDON ---
    {
        "id": 501,
        "name": "The Savoy",
        "city": "London",
        "price_per_night": 720,
        "distance_from_center": 0.3,
        "star_rating": 5.0,
        "amenities": ["Wi-Fi", "Pool", "Gym", "Spa", "Restaurant", "AC", "Bar", "Parking", "Pet Friendly"],
        "bed_size": "King",
        "vicinity": "Strand, Covent Garden, Near Thames River",
        "latitude": 51.5104,
        "longitude": -0.1204,
        "image_url": "https://images.unsplash.com/photo-1554009975-d74653b849f1?auto=format&fit=crop&w=800&q=80"
    },
    {
        "id": 502,
        "name": "CitizenM Tower of London",
        "city": "London",
        "price_per_night": 210,
        "distance_from_center": 2.8,
        "star_rating": 4.0,
        "amenities": ["Wi-Fi", "Restaurant", "AC", "Bar"],
        "bed_size": "King",
        "vicinity": "Trinity Square, Close to Tower Bridge",
        "latitude": 51.5097,
        "longitude": -0.0765,
        "image_url": "https://images.unsplash.com/photo-1512917774080-9991f1c4c750?auto=format&fit=crop&w=800&q=80"
    },
    {
        "id": 503,
        "name": "Tavistock Hotel",
        "city": "London",
        "price_per_night": 115,
        "distance_from_center": 1.6,
        "star_rating": 3.0,
        "amenities": ["Wi-Fi", "AC", "Bar", "Free Breakfast"],
        "bed_size": "Double",
        "vicinity": "Bloomsbury, Close to British Museum",
        "latitude": 51.5244,
        "longitude": -0.1278,
        "image_url": "https://images.unsplash.com/photo-1598928506311-c55ded91a20c?auto=format&fit=crop&w=800&q=80"
    },
    {
        "id": 504,
        "name": "Astor Museum Hostel",
        "city": "London",
        "price_per_night": 45,
        "distance_from_center": 1.2,
        "star_rating": 2.0,
        "amenities": ["Wi-Fi", "Laundry Service"],
        "bed_size": "Single",
        "vicinity": "Bloomsbury, Directly opposite British Museum",
        "latitude": 51.5192,
        "longitude": -0.1265,
        "image_url": "https://images.unsplash.com/photo-1495365200479-c4ed1d35e1aa?auto=format&fit=crop&w=800&q=80"
    },

    # --- DUBAI ---
    {
        "id": 601,
        "name": "Burj Al Arab Jumeirah",
        "city": "Dubai",
        "price_per_night": 1400,
        "distance_from_center": 14.5,
        "star_rating": 5.0,
        "amenities": ["Wi-Fi", "Pool", "Gym", "Spa", "Restaurant", "AC", "Bar", "Free Breakfast", "Parking", "Pet Friendly"],
        "bed_size": "King",
        "vicinity": "Jumeirah Beach, Close to Wild Wadi Waterpark",
        "latitude": 25.1412,
        "longitude": 55.1852,
        "image_url": "https://images.unsplash.com/photo-1582719478250-c89cae4dc85b?auto=format&fit=crop&w=800&q=80"
    },
    {
        "id": 602,
        "name": "Armani Hotel Dubai",
        "city": "Dubai",
        "price_per_night": 520,
        "distance_from_center": 0.1,
        "star_rating": 5.0,
        "amenities": ["Wi-Fi", "Pool", "Gym", "Spa", "Restaurant", "AC", "Bar", "Parking"],
        "bed_size": "King",
        "vicinity": "Burj Khalifa, Downtown Dubai",
        "latitude": 25.1972,
        "longitude": 55.2742,
        "image_url": "https://images.unsplash.com/photo-1529290130-4ca3753253ae?auto=format&fit=crop&w=800&q=80"
    },
    {
        "id": 603,
        "name": "Rove Downtown",
        "city": "Dubai",
        "price_per_night": 110,
        "distance_from_center": 1.2,
        "star_rating": 3.5,
        "amenities": ["Wi-Fi", "Pool", "Gym", "Restaurant", "AC", "Parking"],
        "bed_size": "Queen",
        "vicinity": "Downtown Dubai, Near Dubai Mall",
        "latitude": 25.2015,
        "longitude": 55.2818,
        "image_url": "https://images.unsplash.com/photo-1568495248636-6432b97bd949?auto=format&fit=crop&w=800&q=80"
    },

    # --- SINGAPORE ---
    {
        "id": 701,
        "name": "Marina Bay Sands",
        "city": "Singapore",
        "price_per_night": 650,
        "distance_from_center": 1.5,
        "star_rating": 5.0,
        "amenities": ["Wi-Fi", "Pool", "Gym", "Spa", "Restaurant", "AC", "Bar", "Parking"],
        "bed_size": "King",
        "vicinity": "Bayfront Ave, Marina Bay, Near Gardens by the Bay",
        "latitude": 1.2828,
        "longitude": 103.8609,
        "image_url": "https://images.unsplash.com/photo-1566665797739-1674de7a421a?auto=format&fit=crop&w=800&q=80"
    },
    {
        "id": 702,
        "name": "The Fullerton Hotel Singapore",
        "city": "Singapore",
        "price_per_night": 320,
        "distance_from_center": 0.4,
        "star_rating": 5.0,
        "amenities": ["Wi-Fi", "Pool", "Gym", "Spa", "Restaurant", "AC", "Bar", "Parking"],
        "bed_size": "King",
        "vicinity": "Fullerton Square, Downtown, Close to Merlion Park",
        "latitude": 1.2861,
        "longitude": 103.8528,
        "image_url": "https://images.unsplash.com/photo-1549294413-26f195afcbce?auto=format&fit=crop&w=800&q=80"
    },
    {
        "id": 703,
        "name": "Hotel G Singapore",
        "city": "Singapore",
        "price_per_night": 120,
        "distance_from_center": 1.8,
        "star_rating": 3.5,
        "amenities": ["Wi-Fi", "Gym", "Restaurant", "AC", "Bar"],
        "bed_size": "Double",
        "vicinity": "Middle Road, Bugis Area, Near Subway",
        "latitude": 1.3021,
        "longitude": 103.8504,
        "image_url": "https://images.unsplash.com/photo-1578683010236-d716f9a3f461?auto=format&fit=crop&w=800&q=80"
    }
]

def get_all_cities():
    """Returns a sorted list of all unique cities represented in the database."""
    return sorted(list(set(hotel['city'] for hotel in HOTELS)))

def get_hotel_by_id(hotel_id):
    """Retrieves a specific hotel by its database identifier."""
    for h in HOTELS:
        if h['id'] == hotel_id:
            return h
    return None
