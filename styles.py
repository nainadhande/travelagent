import streamlit as st

def inject_premium_styles():
    """Injects high-end, premium modern styling (fonts, glassmorphism, buttons, cards) into the Streamlit app."""
    premium_css = """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700;800&family=Inter:wght@300;400;500;600;700&display=swap');

    /* Global Typography & Font Overrides */
    html, body, [class*="css"], .stApp {
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
    }
    
    h1, h2, h3, h4, h5, h6, .main-title {
        font-family: 'Outfit', sans-serif !important;
        font-weight: 700;
        color: var(--text-color, #1E293B) !important;
    }

    /* Elegant Hero Banner */
    .hero-container {
        background: linear-gradient(135deg, #1E3A8A 0%, #3B82F6 100%);
        padding: 2.5rem;
        border-radius: 20px;
        color: white;
        margin-bottom: 2rem;
        box-shadow: 0 10px 25px -5px rgba(59, 130, 246, 0.3);
        position: relative;
        overflow: hidden;
    }

    .hero-container::after {
        content: '';
        position: absolute;
        top: -50%;
        right: -30%;
        width: 300px;
        height: 300px;
        background: rgba(255, 255, 255, 0.05);
        border-radius: 50%;
        transform: scale(2);
        pointer-events: none;
    }

    .hero-title {
        font-size: 2.5rem;
        font-weight: 800;
        margin: 0;
        letter-spacing: -0.025em;
        text-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }

    .hero-subtitle {
        font-size: 1.1rem;
        opacity: 0.9;
        margin-top: 0.5rem;
        font-weight: 300;
    }

    /* Styled Glassmorphic Cards for Hotels */
    .hotel-card {
        background: rgba(255, 255, 255, 0.85);
        backdrop-filter: blur(10px);
        -webkit-backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.4);
        border-radius: 16px;
        padding: 1.5rem;
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.04);
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
        margin-bottom: 1.5rem;
        display: flex;
        flex-direction: column;
        justify-content: space-between;
        height: 100%;
        position: relative;
    }

    .hotel-card:hover {
        transform: translateY(-6px);
        box-shadow: 0 20px 40px rgba(59, 130, 246, 0.12);
        border: 1px solid rgba(59, 130, 246, 0.3);
    }

    .hotel-image-container {
        position: relative;
        width: 100%;
        height: 190px;
        border-radius: 12px;
        overflow: hidden;
        margin-bottom: 1rem;
        background-color: #E2E8F0;
    }

    .hotel-img {
        width: 100%;
        height: 100%;
        object-fit: cover;
        transition: transform 0.5s ease;
    }

    .hotel-card:hover .hotel-img {
        transform: scale(1.08);
    }

    /* Star Rating styling */
    .stars {
        color: #FBBF24;
        font-size: 1.05rem;
        font-weight: 700;
        margin: 0.25rem 0;
        display: flex;
        align-items: center;
        gap: 2px;
    }

    .hotel-price {
        position: absolute;
        top: 15px;
        right: 15px;
        background: rgba(15, 23, 42, 0.85);
        backdrop-filter: blur(4px);
        color: white;
        padding: 0.35rem 0.75rem;
        border-radius: 8px;
        font-weight: 700;
        font-size: 0.95rem;
        box-shadow: 0 4px 10px rgba(0,0,0,0.15);
        z-index: 10;
        font-family: 'Outfit', sans-serif;
    }

    .hotel-title-text {
        font-size: 1.25rem;
        font-weight: 700;
        color: #0F172A;
        margin-top: 0.5rem;
        margin-bottom: 0.25rem;
        line-height: 1.3;
        font-family: 'Outfit', sans-serif;
    }

    .hotel-location {
        font-size: 0.85rem;
        color: #64748B;
        margin-bottom: 0.75rem;
        display: flex;
        align-items: center;
        gap: 4px;
        font-weight: 500;
    }

    /* Badges */
    .badge-container {
        display: flex;
        flex-wrap: wrap;
        gap: 6px;
        margin-bottom: 1rem;
    }

    .badge {
        font-size: 0.75rem;
        padding: 0.2rem 0.55rem;
        border-radius: 6px;
        font-weight: 600;
        background-color: #F1F5F9;
        color: #475569;
        border: 1px solid #E2E8F0;
        transition: all 0.2s ease;
        display: inline-flex;
        align-items: center;
        gap: 3px;
    }

    .badge-amenity {
        background-color: #EFF6FF;
        color: #1D4ED8;
        border: 1px solid #DBEAFE;
    }

    .badge-bed {
        background-color: #F0FDF4;
        color: #166534;
        border: 1px solid #DCFCE7;
    }

    .badge-distance {
        background-color: #FFF7ED;
        color: #9A3412;
        border: 1px solid #FFEDD5;
    }

    /* AI Copilot Message Bubbles */
    .chat-bubble {
        padding: 0.85rem 1.1rem;
        border-radius: 14px;
        margin-bottom: 0.75rem;
        font-size: 0.9rem;
        line-height: 1.45;
        max-width: 85%;
        box-shadow: 0 2px 8px rgba(0,0,0,0.03);
    }
    
    .chat-user {
        background-color: #3B82F6;
        color: white;
        margin-left: auto;
        border-bottom-right-radius: 2px;
    }
    
    .chat-agent {
        background-color: var(--secondary-background-color, #F1F5F9);
        color: var(--text-color, #1E293B);
        margin-right: auto;
        border-bottom-left-radius: 2px;
        border: 1px solid var(--border-color, #E2E8F0);
    }

    /* Custom Streamlit component updates */
    .stButton>button {
        background: linear-gradient(135deg, #2563EB 0%, #1D4ED8 100%) !important;
        color: white !important;
        border: none !important;
        border-radius: 10px !important;
        padding: 0.5rem 1.5rem !important;
        font-weight: 600 !important;
        box-shadow: 0 4px 12px rgba(37, 99, 235, 0.2) !important;
        transition: all 0.2s ease !important;
        width: 100%;
    }

    .stButton>button:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 6px 16px rgba(37, 99, 235, 0.3) !important;
    }
    
    .stButton>button:active {
        transform: translateY(0) !important;
    }

    /* Sidebar Dark Theme Styling */
    section[data-testid="stSidebar"],
    section[data-testid="stSidebar"] > div,
    section[data-testid="stSidebar"] > div:first-child {
        background-color: #000000 !important;
        border-right: 1px solid #1E293B !important;
    }
    
    /* All text inside sidebar should be white */
    section[data-testid="stSidebar"] * {
        color: #FFFFFF !important;
    }

    /* Sidebar input fields - dark style */
    section[data-testid="stSidebar"] input,
    section[data-testid="stSidebar"] textarea,
    section[data-testid="stSidebar"] select {
        background-color: #111827 !important;
        color: #FFFFFF !important;
        border: 1px solid #374151 !important;
        border-radius: 8px !important;
    }

    /* Sidebar selectbox / dropdowns */
    section[data-testid="stSidebar"] [data-baseweb="select"] {
        background-color: #111827 !important;
        border: 1px solid #374151 !important;
        border-radius: 8px !important;
    }

    section[data-testid="stSidebar"] [data-baseweb="select"] * {
        background-color: #111827 !important;
        color: #FFFFFF !important;
    }

    /* Slider track/thumb styling */
    section[data-testid="stSidebar"] [data-testid="stSlider"] {
        color: #3B82F6 !important;
    }

    /* Slider thumb label - readable white */
    section[data-testid="stSidebar"] [data-testid="stSlider"] span {
        color: #FFFFFF !important;
    }

    /* Chat agent bubble - matches dark theme */
    section[data-testid="stSidebar"] .chat-agent {
        background-color: #111827 !important;
        color: #FFFFFF !important;
        border: 1px solid #374151 !important;
    }

    section[data-testid="stSidebar"] .chat-user {
        background-color: #3B82F6 !important;
        color: #FFFFFF !important;
    }

    section[data-testid="stSidebar"] hr {
        border-top: 1px solid #1E293B !important;
    }
    
    /* Hide default Streamlit footers/menus for cleaner look */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    </style>
    """
    st.markdown(premium_css, unsafe_allow_html=True)


def get_hotel_card_html(hotel):
    """Generates the HTML representation for a single hotel card, matching our premium CSS."""
    # Convert star rating into star icons
    stars_html = "★" * int(hotel['star_rating'])
    # Handle fractional stars (e.g. 4.5)
    if hotel['star_rating'] % 1 >= 0.5:
        stars_html += "½"
    
    # Restrict stars to 5 max string display length
    stars_html = stars_html[:5]

    # Generate badges for amenities (show first 3 key amenities to keep UI tidy)
    amenity_badges = ""
    for am in hotel['amenities'][:3]:
        # Simple icon mapping
        icon = "📶" if "Wi" in am else "🏊" if "Pool" in am else "💪" if "Gym" in am else "💆" if "Spa" in am else "🍴" if "Rest" in am else "🚗" if "Park" in am else "🍳" if "Break" in am else "❄️" if "AC" in am else "🐾" if "Pet" in am else "🍹"
        amenity_badges += f'<span class="badge badge-amenity">{icon} {am}</span>'

    # Distance badge
    distance_badge = f'<span class="badge badge-distance">📍 {hotel["distance_from_center"]} km from center</span>'
    
    # Bed size badge
    bed_icon = "🛏️"
    bed_badge = f'<span class="badge badge-bed">{bed_icon} {hotel["bed_size"]} Bed</span>'

    html = f"""
    <div class="hotel-card">
        <div class="hotel-price">${hotel['price_per_night']} / night</div>
        <div class="hotel-image-container">
            <img class="hotel-img" src="{hotel['image_url']}" alt="{hotel['name']}">
        </div>
        <div>
            <div class="stars">{" ".join(list(stars_html))} <span style="color: #64748B; font-size: 0.85rem; font-weight: 500; margin-left: 5px;">({hotel['star_rating']}★)</span></div>
            <h3 class="hotel-title-text">{hotel['name']}</h3>
            <div class="hotel-location">📍 {hotel['vicinity']}</div>
            <div class="badge-container">
                {distance_badge}
                {bed_badge}
                {amenity_badges}
            </div>
        </div>
    </div>
    """
    return html
