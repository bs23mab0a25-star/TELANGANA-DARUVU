# data.py

CATEGORIES = [
    {"id": "dappu",          "name": "Dappu",           "emoji": "🥁", "desc": "Traditional Dalit drum art"},
    {"id": "perini",         "name": "Perini",          "emoji": "💃", "desc": "Ancient Shiva warrior dance"},
    {"id": "oggu_katha",     "name": "Oggu Katha",      "emoji": "🎵", "desc": "Mythological storytelling"},
    {"id": "chindu",         "name": "Chindu Bhagavatam","emoji": "🎭", "desc": "Folk theater tradition"},
    {"id": "tolu_bommalata", "name": "Tolu Bommalata",  "emoji": "🪆", "desc": "Shadow puppet art"},
    {"id": "burra_katha",    "name": "Burra Katha",     "emoji": "📯", "desc": "Narrative singing art"},
    {"id": "golla_suddulu",  "name": "Golla Suddulu",   "emoji": "🐄", "desc": "Shepherd community art"},
    {"id": "lambadi",        "name": "Lambadi Dance",   "emoji": "🪅", "desc": "Tribal colorful dance"},
]

ARTISTS = [
    {
        "id": 1,
        "name": "Ramaiah Dappu Toli",
        "category": "dappu",
        "category_name": "Dappu",
        "members": 12,
        "rating": 4.8,
        "reviews_count": 127,
        "price_per_event": 8500,
        "price_half_day": 5000,
        "price_full_day": 9000,
        "location": "Warangal",
        "district": "Warangal Urban",
        "experience_years": 25,
        "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/3/3f/Placeholder_view_vector.svg/480px-Placeholder_view_vector.svg.png",
        "gallery": [
            "https://upload.wikimedia.org/wikipedia/commons/thumb/3/3f/Placeholder_view_vector.svg/480px-Placeholder_view_vector.svg.png",
            "https://upload.wikimedia.org/wikipedia/commons/thumb/3/3f/Placeholder_view_vector.svg/480px-Placeholder_view_vector.svg.png",
        ],
        "description": "Ramaiah Dappu Toli is one of the most celebrated Dappu ensembles in Telangana, with 25+ years of performing at weddings, festivals, and cultural events. Their rhythmic beats of the traditional Dappu drum echo the spirit of Telangana's rich heritage.",
        "video_url": "",
        "languages": ["Telugu", "Hindi"],
        "booked_dates": ["2025-06-15", "2025-06-20", "2025-06-25"],
        "phone": "+91 98765 43210",
        "email": "ramaiah.dappu@example.com",
        "awards": ["State Best Folk Artist 2022", "Telangana Ratna 2019"],
    },
    {
        "id": 2,
        "name": "Shyamala Perini Group",
        "category": "perini",
        "category_name": "Perini",
        "members": 8,
        "rating": 4.9,
        "reviews_count": 89,
        "price_per_event": 12000,
        "price_half_day": 7000,
        "price_full_day": 13000,
        "location": "Hyderabad",
        "district": "Hyderabad",
        "experience_years": 18,
        "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/3/3f/Placeholder_view_vector.svg/480px-Placeholder_view_vector.svg.png",
        "gallery": [
            "https://upload.wikimedia.org/wikipedia/commons/thumb/3/3f/Placeholder_view_vector.svg/480px-Placeholder_view_vector.svg.png",
        ],
        "description": "Shyamala Perini Group revives the ancient warrior dance of Lord Shiva's devotees. Known for their powerful footwork and energetic performances, they have graced national stages and international cultural festivals.",
        "video_url": "",
        "languages": ["Telugu", "Sanskrit"],
        "booked_dates": ["2025-06-18", "2025-06-22"],
        "phone": "+91 87654 32109",
        "email": "shyamala.perini@example.com",
        "awards": ["National Folk Dance Award 2023", "Sangeet Natak Academy Recognition"],
    },
    {
        "id": 3,
        "name": "Yellaiah Oggu Katha Mandali",
        "category": "oggu_katha",
        "category_name": "Oggu Katha",
        "members": 5,
        "rating": 4.7,
        "reviews_count": 64,
        "price_per_event": 6000,
        "price_half_day": 3500,
        "price_full_day": 6500,
        "location": "Nizamabad",
        "district": "Nizamabad",
        "experience_years": 30,
        "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/3/3f/Placeholder_view_vector.svg/480px-Placeholder_view_vector.svg.png",
        "gallery": [
            "https://upload.wikimedia.org/wikipedia/commons/thumb/3/3f/Placeholder_view_vector.svg/480px-Placeholder_view_vector.svg.png",
        ],
        "description": "Yellaiah and his troupe are masters of Oggu Katha — mythological narratives sung in praise of Lord Mallanna of Komuravelli. Their captivating storytelling blends music, drama, and devotion.",
        "video_url": "",
        "languages": ["Telugu"],
        "booked_dates": ["2025-06-10", "2025-06-28"],
        "phone": "+91 76543 21098",
        "email": "yellaiah.oggu@example.com",
        "awards": ["Telangana Folk Heritage Award 2021"],
    },
    {
        "id": 4,
        "name": "Laxmi Chindu Natya Kendra",
        "category": "chindu",
        "category_name": "Chindu Bhagavatam",
        "members": 10,
        "rating": 4.6,
        "reviews_count": 53,
        "price_per_event": 10000,
        "price_half_day": 6000,
        "price_full_day": 11000,
        "location": "Karimnagar",
        "district": "Karimnagar",
        "experience_years": 20,
        "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/3/3f/Placeholder_view_vector.svg/480px-Placeholder_view_vector.svg.png",
        "gallery": [
            "https://upload.wikimedia.org/wikipedia/commons/thumb/3/3f/Placeholder_view_vector.svg/480px-Placeholder_view_vector.svg.png",
        ],
        "description": "Laxmi Chindu Natya Kendra performs the traditional Chindu Bhagavatam, a folk theater form unique to Telangana, combining music, dance, and mythological drama in vibrant costumes.",
        "video_url": "",
        "languages": ["Telugu"],
        "booked_dates": ["2025-06-12", "2025-06-19"],
        "phone": "+91 65432 10987",
        "email": "laxmi.chindu@example.com",
        "awards": ["District Best Folk Group 2022"],
    },
    {
        "id": 5,
        "name": "Pochaiah Shadow Puppets",
        "category": "tolu_bommalata",
        "category_name": "Tolu Bommalata",
        "members": 4,
        "rating": 4.5,
        "reviews_count": 41,
        "price_per_event": 7000,
        "price_half_day": 4000,
        "price_full_day": 7500,
        "location": "Nalgonda",
        "district": "Nalgonda",
        "experience_years": 35,
        "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/3/3f/Placeholder_view_vector.svg/480px-Placeholder_view_vector.svg.png",
        "gallery": [
            "https://upload.wikimedia.org/wikipedia/commons/thumb/3/3f/Placeholder_view_vector.svg/480px-Placeholder_view_vector.svg.png",
        ],
        "description": "Pochaiah carries forward the 3,000-year-old tradition of Tolu Bommalata — leather shadow puppetry. His intricate puppets and dramatic narratives from Ramayana and Mahabharata are a visual feast.",
        "video_url": "",
        "languages": ["Telugu", "Hindi"],
        "booked_dates": ["2025-06-14"],
        "phone": "+91 54321 09876",
        "email": "pochaiah.puppets@example.com",
        "awards": ["UNESCO Intangible Heritage Performer 2020"],
    },
    {
        "id": 6,
        "name": "Srinivas Burra Katha Party",
        "category": "burra_katha",
        "category_name": "Burra Katha",
        "members": 3,
        "rating": 4.7,
        "reviews_count": 78,
        "price_per_event": 5500,
        "price_half_day": 3000,
        "price_full_day": 6000,
        "location": "Khammam",
        "district": "Khammam",
        "experience_years": 22,
        "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/3/3f/Placeholder_view_vector.svg/480px-Placeholder_view_vector.svg.png",
        "gallery": [
            "https://upload.wikimedia.org/wikipedia/commons/thumb/3/3f/Placeholder_view_vector.svg/480px-Placeholder_view_vector.svg.png",
        ],
        "description": "Srinivas and his duo perform Burra Katha — a narrative art form using the 'Burra' (skull-shaped instrument) to tell epic tales. Their energetic storytelling and humor captivate audiences of all ages.",
        "video_url": "",
        "languages": ["Telugu"],
        "booked_dates": ["2025-06-16", "2025-06-23"],
        "phone": "+91 43210 98765",
        "email": "srinivas.burra@example.com",
        "awards": ["State Cultural Excellence Award 2023"],
    },
]

SAMPLE_BOOKINGS = [
    {
        "id": "BK001",
        "artist_id": 1,
        "artist_name": "Ramaiah Dappu Toli",
        "category": "Dappu",
        "event_type": "Wedding",
        "date": "2025-06-15",
        "time": "10:00 AM",
        "location": "Warangal",
        "address": "Plot 45, Hanamkonda, Warangal",
        "duration": "Full Day",
        "amount": 9000,
        "status": "confirmed",
        "members": 12,
    },
    {
        "id": "BK002",
        "artist_id": 2,
        "artist_name": "Shyamala Perini Group",
        "category": "Perini",
        "event_type": "Festival",
        "date": "2025-05-20",
        "time": "06:00 PM",
        "location": "Hyderabad",
        "address": "Shilpa Kala Vedika, Madhapur",
        "duration": "Half Day",
        "amount": 7000,
        "status": "completed",
        "members": 8,
    },
    {
        "id": "BK003",
        "artist_id": 3,
        "artist_name": "Yellaiah Oggu Katha Mandali",
        "category": "Oggu Katha",
        "event_type": "Religious Ceremony",
        "date": "2025-05-10",
        "time": "08:00 AM",
        "location": "Nizamabad",
        "address": "Near Komuravelli Temple Road",
        "duration": "Full Day",
        "amount": 6500,
        "status": "completed",
        "members": 5,
    },
    {
        "id": "BK004",
        "artist_id": 4,
        "artist_name": "Laxmi Chindu Natya Kendra",
        "category": "Chindu Bhagavatam",
        "event_type": "Cultural Event",
        "date": "2025-07-04",
        "time": "05:00 PM",
        "location": "Karimnagar",
        "address": "Town Hall, Karimnagar",
        "duration": "Full Day",
        "amount": 11000,
        "status": "pending",
        "members": 10,
    },
    {
        "id": "BK005",
        "artist_id": 5,
        "artist_name": "Pochaiah Shadow Puppets",
        "category": "Tolu Bommalata",
        "event_type": "School Event",
        "date": "2025-04-25",
        "time": "11:00 AM",
        "location": "Nalgonda",
        "address": "ZP High School, Nalgonda",
        "duration": "Half Day",
        "amount": 4000,
        "status": "cancelled",
        "members": 4,
    },
]

LOCATIONS = [
    "All Locations", "Hyderabad", "Warangal", "Karimnagar",
    "Nizamabad", "Khammam", "Nalgonda", "Adilabad",
    "Mahbubnagar", "Medak", "Rangareddy",
]

EVENT_TYPES = [
    "Wedding", "Engagement", "Birthday Party", "Festival",
    "Religious Ceremony", "Corporate Event", "Cultural Event",
    "School Event", "Government Event", "Private Party",
]

TIME_SLOTS = [
    "06:00 AM", "07:00 AM", "08:00 AM", "09:00 AM", "10:00 AM",
    "11:00 AM", "12:00 PM", "01:00 PM", "02:00 PM", "03:00 PM",
    "04:00 PM", "05:00 PM", "06:00 PM", "07:00 PM", "08:00 PM",
]

DURATION_OPTIONS = {
    "Half Day (4 hrs)": "half_day",
    "Full Day (8 hrs)": "full_day",
    "Per Event": "per_event",
}

REVIEWS = [
    {"booking_id": "BK002", "artist_id": 2, "user": "Suresh K.", "rating": 5, "comment": "Absolutely mesmerizing performance! The Perini dancers were electrifying. Highly recommended for any cultural event.", "date": "2025-05-22"},
    {"booking_id": "BK003", "artist_id": 3, "user": "Padma R.", "rating": 5, "comment": "Yellaiah garu's Oggu Katha brought tears to my eyes. Pure devotion and incredible talent. Will book again!", "date": "2025-05-12"},
    {"booking_id": "BK002", "artist_id": 1, "user": "Ravi T.", "rating": 4, "comment": "Great Dappu performance at our wedding. The beats were powerful and the team was very professional.", "date": "2025-04-10"},
    {"booking_id": "BK005", "artist_id": 5, "user": "Meena S.", "rating": 5, "comment": "Pochaiah garu's shadow puppets were a hit with the kids and adults alike. A living legend!", "date": "2025-04-27"},
]

def get_artist_by_id(artist_id):
    for artist in ARTISTS:
        if artist["id"] == int(artist_id):
            return artist
    return None

def get_artists_by_category(category):
    if category == "all":
        return ARTISTS
    return [a for a in ARTISTS if a["category"] == category]

def get_reviews_by_artist(artist_id):
    return [r for r in REVIEWS if r["artist_id"] == int(artist_id)]

def get_top_artists(n=4):
    return sorted(ARTISTS, key=lambda x: x["rating"], reverse=True)[:n]

UPCOMING_EVENTS = [
    {"name": "Bathukamma Utsavalu 2025", "date": "Sep 29 - Oct 7, 2025", "location": "All Districts", "emoji": "🌸"},
    {"name": "Warangal Folk Festival",   "date": "Jul 15, 2025",         "location": "Warangal",     "emoji": "🥁"},
    {"name": "Hyderabad Cultural Mela",  "date": "Aug 5, 2025",          "location": "Hyderabad",    "emoji": "🎭"},
    {"name": "Telangana Formation Day",  "date": "Jun 2, 2025",          "location": "Statewide",    "emoji": "🎆"},
]
