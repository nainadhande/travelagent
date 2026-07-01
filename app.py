import streamlit as st
import datetime
import pandas as pd
import re
import json
import plotly.express as px

try:
    import google.generativeai as genai
    HAS_GEMINI = True
except ImportError:
    HAS_GEMINI = False

try:
    from openai import OpenAI
    HAS_OPENAI = True
except ImportError:
    HAS_OPENAI = False

try:
    from groq import Groq
    HAS_GROQ = True
except ImportError:
    HAS_GROQ = False

# Import custom libraries
from styles import inject_premium_styles, get_hotel_card_html
from hotel_database import get_all_cities, HOTELS
from search_engine import search_hotels_for_city

# Set up page configurations
st.set_page_config(
    page_title="VoyageAI - Premium Travel Concierge",
    page_icon="✈️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Inject our gorgeous custom CSS styling
inject_premium_styles()

# Initialize Session States for Filters and Chat
if 'initialized' not in st.session_state:
    st.session_state.initialized = True
    st.session_state.city_select = "Paris"
    st.session_state.custom_city = ""
    st.session_state.max_price = 1000
    st.session_state.max_distance = 15.0
    st.session_state.min_stars = 3.0
    st.session_state.selected_amenities = []
    st.session_state.bed_size = "Any"
    st.session_state.dates = (datetime.date.today(), datetime.date.today() + datetime.timedelta(days=3))
    st.session_state.vicinity_search = ""
    st.session_state.ai_engine_select = "Voyage Local Parser (No Key)"
    st.session_state.ai_api_key = ""
    st.session_state.copilot_messages = [
        {"role": "agent", "content": "Bonjour! I am **Voyage**, your personal AI Travel Concierge. ✈️\n\nTell me where you want to go and your preferences (e.g., *'I want a 5-star hotel in London under $300 with a pool'*), and I will instantly tailor the perfect stay list for you!"}
    ]

def call_ai_engine(prompt, engine_type, api_key):
    """
    Calls the selected AI Engine (Gemini or OpenAI) with the customized system prompt.
    Returns (parsed_json_dict, conversational_response_string).
    """
    system_prompt = """
You are Voyage, an elite AI Travel Concierge.
Your task is to analyze the user's travel request and do two things:
1. Identify and extract matching search filters based on their input.
2. Give a warm, detailed, professional travel concierge recommendation response.

You MUST output the structured search filters inside a JSON block enclosed within ---JSON--- tags.
Following the ---JSON--- block, provide your warm conversational response.

The JSON object must have EXACTLY this structure (omit fields not specified by user as null, or use your travel expertise to estimate/suggest a reasonable value based on their query):
{
  "city": string or null,
  "budget": integer or null (maximum price per night in USD),
  "distance": float or null (maximum distance from center in km),
  "stars": float or null (minimum star rating),
  "bed_size": string or null (valid: "Single", "Double", "Queen", "King"),
  "amenities": array of strings or null (valid: "Wi-Fi", "Pool", "Gym", "Spa", "Restaurant", "AC", "Bar", "Free Breakfast", "Parking", "Pet Friendly"),
  "vicinity": string or null (target attraction or landmark)
}

Example output format:
---JSON---
{
  "city": "Paris",
  "budget": 300,
  "distance": 5.0,
  "stars": 4.0,
  "bed_size": "King",
  "amenities": ["Wi-Fi", "Pool"],
  "vicinity": "Eiffel Tower"
}
---JSON---
Bonjour! I've updated your filters for a wonderful stay in Paris near the Eiffel Tower...
"""

    try:
        if engine_type == "Google Gemini AI (Recommended)" and HAS_GEMINI:
            genai.configure(api_key=api_key)
            model = genai.GenerativeModel(
                model_name="gemini-1.5-flash",
                system_instruction=system_prompt
            )
            response = model.generate_content(prompt)
            full_text = response.text
        elif engine_type == "OpenAI GPT" and HAS_OPENAI:
            client = OpenAI(api_key=api_key)
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": prompt}
                ]
            )
            full_text = response.choices[0].message.content
        elif engine_type == "Groq AI (Ultra Fast)" and HAS_GROQ:
            client = Groq(api_key=api_key)
            response = client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": prompt}
                ]
            )
            full_text = response.choices[0].message.content
        else:
            return None, "Error: Selected AI engine package is not installed or unavailable."
            
        # Parse output
        json_pattern = r"---JSON---\s*(\{.*?\})\s*---JSON---"
        match = re.search(json_pattern, full_text, re.DOTALL)
        
        parsed_json = None
        conversational_text = full_text
        
        if match:
            json_str = match.group(1)
            parsed_json = json.loads(json_str)
            # Remove JSON block from final conversational text
            conversational_text = re.sub(json_pattern, "", full_text, flags=re.DOTALL).strip()
            
        return parsed_json, conversational_text
    except Exception as e:
        return None, f"⚠️ AI Engine Error: {str(e)}\n\n(Falling back to local heuristic parsing...)"

def parse_copilot_query(query):
    """
    Parses a natural language query in real-time, extracts filter preferences,
    and updates session state variables.
    """
    query_lower = query.lower()
    feedback_points = []
    
    # 1. City Parsing
    cities_map = {
        "paris": "Paris", "new york": "New York", "goa": "Goa", 
        "tokyo": "Tokyo", "london": "London", "dubai": "Dubai", 
        "singapore": "Singapore", "rome": "Rome", "sydney": "Sydney", 
        "mumbai": "Mumbai", "barcelona": "Barcelona"
    }
    detected_city = None
    for keyword, formal_name in cities_map.items():
        if keyword in query_lower:
            detected_city = formal_name
            break
            
    # Generic city regex scan (e.g. "in Rome", "to Tokyo", "visit Mumbai")
    if not detected_city:
        city_regex = re.search(r'(?:in|to|visit|stay at|for)\s+([a-zA-Z\s]{3,15})', query, re.IGNORECASE)
        if city_regex:
            potential_city = city_regex.group(1).strip().title()
            # Clean common filler words
            for word in ["Hotel", "A ", "The ", "Some ", "Cheap ", "Luxury "]:
                potential_city = potential_city.replace(word, "")
            if potential_city:
                detected_city = potential_city

    if detected_city:
        # Check if it's in our pre-selected list
        available_presets = get_all_cities()
        if detected_city in available_presets:
            st.session_state.city_select = detected_city
            st.session_state.custom_city = ""
        else:
            st.session_state.city_select = "Other (Enter Below...)"
            st.session_state.custom_city = detected_city
        feedback_points.append(f"📍 Destination set to **{detected_city}**")

    # 2. Budget/Price Parsing
    price_match = re.search(r'(?:under|below|max|budget of|less than|\$)\s*(\d{2,4})', query_lower)
    if price_match:
        price_val = int(price_match.group(1))
        st.session_state.max_price = min(max(50, price_val), 1000)
        feedback_points.append(f"💰 Max Budget adjusted to **${st.session_state.max_price}/night**")
    elif "cheap" in query_lower or "budget" in query_lower:
        st.session_state.max_price = 150
        feedback_points.append("💰 Preset budget filters to **Economy (<$150/night)**")
    elif "luxury" in query_lower or "expensive" in query_lower or "high end" in query_lower:
        st.session_state.max_price = 1000
        st.session_state.min_stars = 4.5
        feedback_points.append("💎 Adjusted to **Luxury Stays** (4.5+ ★)")

    # 3. Star Rating Parsing
    stars_match = re.search(r'(\d)\s*(?:star|-star|\*)', query_lower)
    if stars_match:
        star_val = float(stars_match.group(1))
        st.session_state.min_stars = min(max(1.0, star_val), 5.0)
        feedback_points.append(f"⭐ Rating filtered to **{st.session_state.min_stars}+ Stars**")

    # 4. Bed Size Parsing
    for bed in ["king", "queen", "double", "single"]:
        if bed in query_lower:
            st.session_state.bed_size = bed.title()
            feedback_points.append(f"🛏️ Bed size configured to **{st.session_state.bed_size}**")
            break

    # 5. Amenities Parsing
    amenity_keywords = {
        "wifi": "Wi-Fi", "wi-fi": "Wi-Fi", "internet": "Wi-Fi",
        "pool": "Pool", "swimming": "Pool",
        "gym": "Gym", "fitness": "Gym", "workout": "Gym",
        "spa": "Spa", "massage": "Spa", "sauna": "Spa",
        "restaurant": "Restaurant", "food": "Restaurant", "dining": "Restaurant",
        "ac": "AC", "air condition": "AC", "cooler": "AC",
        "bar": "Bar", "pub": "Bar", "drinks": "Bar",
        "breakfast": "Free Breakfast",
        "parking": "Parking", "garage": "Parking",
        "pet": "Pet Friendly", "dog": "Pet Friendly", "cat": "Pet Friendly"
    }
    new_amenities = []
    for keyword, formal_name in amenity_keywords.items():
        if keyword in query_lower and formal_name not in new_amenities:
            new_amenities.append(formal_name)
    
    if new_amenities:
        st.session_state.selected_amenities = list(set(st.session_state.selected_amenities + new_amenities))
        feedback_points.append(f"✨ Selected Amenities: {', '.join([f'**{a}**' for a in new_amenities])}")

    # 6. Vicinity / Landmarks Parsing
    vicinity_keywords = ["near", "close to", "vicinity of", "next to", "view of", "facing"]
    for vk in vicinity_keywords:
        match = re.search(fr'{vk}\s+([a-zA-Z\s]{3,20})', query_lower)
        if match:
            attraction_name = match.group(1).strip().title()
            # Clean common filler words
            for w in ["Hotel", "The", "A", "My"]:
                attraction_name = attraction_name.replace(w, "").strip()
            if attraction_name:
                st.session_state.vicinity_search = attraction_name
                feedback_points.append(f"🏖️ Landmark target set to **\"{attraction_name}\"**")
                break

    # Generate Agent response
    if feedback_points:
        response = "Absolutely! I have set up your concierge dashboard with the following criteria:\n\n"
        response += "\n".join([f"- {pt}" for pt in feedback_points])
        response += "\n\nI have refreshed the hotel directory matching your exact preferences! Let me know if you would like to adjust anything."
    else:
        response = "I heard you! I'm searching for the best stays. Could you clarify which city or budget constraints you'd prefer? Or type e.g. *'Paris under $200'*."

    return response

# --- HERO SECTION ---
st.markdown("""
<div class="hero-container">
    <h1 class="hero-title">VoyageAI • Premium Travel Concierge</h1>
    <div class="hero-subtitle">Bespoke stays, custom-tailored to your exact coordinates, budget, style, and desires.</div>
</div>
""", unsafe_allow_html=True)

# Layout Setup: Left Sidebar (AI Copilot + Manual Filters) | Right Main Content (Tabs)
with st.sidebar:
    st.markdown('<h2 style="font-family:\'Outfit\',sans-serif; margin-top:0;">🧠 AI Engine Settings</h2>', unsafe_allow_html=True)
    
    available_engines = ["Voyage Local Parser (No Key)"]
    if HAS_GROQ:
        available_engines.append("Groq AI (Ultra Fast)")
    if HAS_GEMINI:
        available_engines.append("Google Gemini AI (Recommended)")
    if HAS_OPENAI:
        available_engines.append("OpenAI GPT")
        
    ai_engine = st.selectbox(
        "Select AI Model:",
        options=available_engines,
        key="ai_engine_select"
    )
    
    if ai_engine != "Voyage Local Parser (No Key)":
        st.text_input(
            "Enter API Key:",
            type="password",
            placeholder="AI API Key...",
            key="ai_api_key"
        )
    else:
        st.session_state.ai_api_key = ""
        
    st.markdown('<hr style="margin: 0.8rem 0; border: none; border-top: 1px solid #E2E8F0;" />', unsafe_allow_html=True)
    st.markdown('<h2 style="font-family:\'Outfit\',sans-serif; margin-top:0;">🤖 AI Travel Agent</h2>', unsafe_allow_html=True)
    
    # Render AI Copilot Chat Window
    chat_container = st.container(height=300)
    with chat_container:
        for msg in st.session_state.copilot_messages:
            role_class = "chat-user" if msg["role"] == "user" else "chat-agent"
            st.markdown(f'<div class="chat-bubble {role_class}">{msg["content"]}</div>', unsafe_allow_html=True)
    
    # Input for AI Copilot
    def submit_chat():
        user_text = st.session_state.copilot_input
        if user_text.strip():
            # Add user message to log
            st.session_state.copilot_messages.append({"role": "user", "content": user_text})
            
            selected_engine = st.session_state.ai_engine_select
            api_key = st.session_state.ai_api_key
            
            # Check if using live LLM engine
            if selected_engine != "Voyage Local Parser (No Key)" and api_key.strip():
                with st.spinner("Voyage AI Concierge is thinking..."):
                    parsed_json, agent_reply = call_ai_engine(user_text, selected_engine, api_key)
                
                # If we got a parsed JSON block, update session state filters
                if parsed_json:
                    feedback_msg = []
                    if parsed_json.get("city"):
                        city_val = parsed_json["city"].strip().title()
                        available_presets = get_all_cities()
                        if city_val in available_presets:
                            st.session_state.city_select = city_val
                            st.session_state.custom_city = ""
                        else:
                            st.session_state.city_select = "Other (Enter Below...)"
                            st.session_state.custom_city = city_val
                        feedback_msg.append(f"📍 Destination: **{city_val}**")
                        
                    if parsed_json.get("budget"):
                        st.session_state.max_price = min(max(40, int(parsed_json["budget"])), 1500)
                        feedback_msg.append(f"💰 Max Budget: **${st.session_state.max_price}**")
                        
                    if parsed_json.get("distance"):
                        st.session_state.max_distance = min(max(0.5, float(parsed_json["distance"])), 30.0)
                        feedback_msg.append(f"📍 Distance: **{st.session_state.max_distance} km**")
                        
                    if parsed_json.get("stars"):
                        st.session_state.min_stars = min(max(1.0, float(parsed_json["stars"])), 5.0)
                        feedback_msg.append(f"⭐ Min Stars: **{st.session_state.min_stars}★**")
                        
                    if parsed_json.get("bed_size"):
                        bed_val = parsed_json["bed_size"].strip().title()
                        if bed_val in ["Single", "Double", "Queen", "King"]:
                            st.session_state.bed_size = bed_val
                            feedback_msg.append(f"🛏️ Bed Size: **{bed_val}**")
                            
                    if parsed_json.get("vicinity"):
                        st.session_state.vicinity_search = parsed_json["vicinity"].strip()
                        feedback_msg.append(f"🏖️ Landmark target: **\"{st.session_state.vicinity_search}\"**")
                        
                    if parsed_json.get("amenities"):
                        parsed_amenities = parsed_json["amenities"]
                        valid_amenities = ["Wi-Fi", "Pool", "Gym", "Spa", "Restaurant", "AC", "Bar", "Free Breakfast", "Parking", "Pet Friendly"]
                        new_amenities = [a for a in parsed_amenities if a in valid_amenities]
                        if new_amenities:
                            st.session_state.selected_amenities = list(set(st.session_state.selected_amenities + new_amenities))
                            feedback_msg.append(f"✨ Amenities: {', '.join([f'**{a}**' for a in new_amenities])}")
                            
                    # Append active feedback inside the chat if appropriate
                    if feedback_msg and "concierge dashboard" not in agent_reply.lower():
                        agent_reply += "\n\n**Filters Configured:**\n" + "\n".join([f"- {m}" for m in feedback_msg])
                else:
                    # Fallback to local parser inside LLM call error
                    local_reply = parse_copilot_query(user_text)
                    agent_reply = f"{agent_reply}\n\n*Heuristic Fallback response:*\n{local_reply}"
            else:
                # Use standard heuristic parser
                agent_reply = parse_copilot_query(user_text)
                
            # Add agent response to log
            st.session_state.copilot_messages.append({"role": "agent", "content": agent_reply})
            # Reset text input
            st.session_state.copilot_input = ""

    st.text_input(
        "Chat with Voyage:",
        placeholder="e.g., 5-star hotel in London near Big Ben with gym...",
        key="copilot_input",
        on_change=submit_chat
    )

    st.markdown('<hr style="margin: 1.25rem 0; border: none; border-top: 1px solid #E2E8F0;" />', unsafe_allow_html=True)
    st.markdown('<h2 style="font-family:\'Outfit\',sans-serif; margin:0 0 10px 0;">🎛️ Concierge Filters</h2>', unsafe_allow_html=True)
    
    # --- MANUAL FILTER INPUT CONTROLS ---
    
    # City Preference
    city_options = get_all_cities() + ["Other (Enter Below...)"]
    selected_city_option = st.selectbox(
        "Preferred Destination City:",
        options=city_options,
        key="city_select"
    )
    
    # Fallback Custom City Input
    if selected_city_option == "Other (Enter Below...)":
        active_city = st.text_input(
            "Enter City Name:",
            placeholder="e.g. Rome, Sydney, Mumbai...",
            key="custom_city"
        )
    else:
        active_city = selected_city_option
        st.session_state.custom_city = ""

    # Dates Selector
    dates = st.date_input(
        "Dates of Stay (Check-in - Check-out):",
        min_value=datetime.date.today(),
        key="dates"
    )

    # Budget Slider
    max_price = st.slider(
        "Maximum Budget (per night USD):",
        min_value=40,
        max_value=1500,
        step=10,
        format="$%d",
        key="max_price"
    )

    # Distance Slider
    max_distance = st.slider(
        "Maximum Distance from City Center:",
        min_value=0.5,
        max_value=30.0,
        step=0.5,
        format="%.1f km",
        key="max_distance"
    )

    # Star Rating Selector
    min_stars = st.select_slider(
        "Minimum Star Rating:",
        options=[1.0, 2.0, 3.0, 3.5, 4.0, 4.5, 5.0],
        key="min_stars"
    )

    # Bed Size Selector
    bed_size = st.selectbox(
        "Preferred Bed Size:",
        options=["Any", "Single", "Double", "Queen", "King"],
        key="bed_size"
    )

    # Vicinity text search
    vicinity_search = st.text_input(
        "Vicinity to Landmark / Attraction:",
        placeholder="e.g. Beach, Louvre, Metro...",
        key="vicinity_search"
    )

    # Amenities Multi-select
    all_amenities = ["Wi-Fi", "Pool", "Gym", "Spa", "Restaurant", "AC", "Bar", "Free Breakfast", "Parking", "Pet Friendly"]
    selected_amenities = st.multiselect(
        "Required Amenities:",
        options=all_amenities,
        key="selected_amenities"
    )

    # Reset Filters Button
    if st.button("🔄 Reset All Filters"):
        st.session_state.city_select = "Paris"
        st.session_state.custom_city = ""
        st.session_state.max_price = 1000
        st.session_state.max_distance = 15.0
        st.session_state.min_stars = 3.0
        st.session_state.selected_amenities = []
        st.session_state.bed_size = "Any"
        st.session_state.dates = (datetime.date.today(), datetime.date.today() + datetime.timedelta(days=3))
        st.session_state.vicinity_search = ""
        st.session_state.copilot_messages = [
            {"role": "agent", "content": "Filters reset. Let me know what you are looking for next!"}
        ]
        st.rerun()

# --- MAIN CONTENT AREA ---

# Determine check-in and check-out days & nights count
num_nights = 3
if isinstance(dates, tuple) and len(dates) == 2:
    check_in, check_out = dates
    num_nights = max(1, (check_out - check_in).days)
else:
    check_in = dates
    check_out = dates + datetime.timedelta(days=3)

# 1. Fetch hotels for the chosen city (using live fallback if necessary)
if active_city and active_city.strip() != "":
    matching_hotels = search_hotels_for_city(active_city)
else:
    matching_hotels = search_hotels_for_city("Paris")  # default to Paris if empty

# 2. Apply criteria filtering locally
filtered_hotels = []
for hotel in matching_hotels:
    # Price
    if hotel['price_per_night'] > max_price:
        continue
    # Distance
    if hotel['distance_from_center'] > max_distance:
        continue
    # Star Rating
    if hotel['star_rating'] < min_stars:
        continue
    # Bed Size
    if bed_size != "Any" and hotel['bed_size'] != bed_size:
        continue
    # Attraction Vicinity Text Search
    if vicinity_search.strip() != "":
        pattern = vicinity_search.strip().lower()
        if pattern not in hotel['vicinity'].lower() and pattern not in hotel['name'].lower():
            continue
    # Amenities check (hotel must contain all selected amenities)
    has_all_amenities = True
    for am in selected_amenities:
        if am not in hotel['amenities']:
            has_all_amenities = False
            break
    if not has_all_amenities:
        continue
        
    filtered_hotels.append(hotel)

# Display Tabs
tab_directory, tab_map, tab_analytics = st.tabs([
    "🏨 Premium Stays Directory", 
    "🗺️ Interactive Location Map", 
    "📊 Price & Distance Analytics"
])

with tab_directory:
    # Summary Info Card
    st.markdown(f"""
    <div style="background-color: var(--secondary-background-color, #F8FAFC); border-radius: 12px; padding: 1rem 1.5rem; margin-bottom: 1.5rem; border: 1px solid rgba(128, 128, 128, 0.2); display: flex; justify-content: space-between; align-items: center;">
        <div>
            <span style="font-weight: 700; color: var(--primary-color, #1E3A8A); font-size: 1.1rem;">📍 Stays in {active_city if active_city else 'Paris'}</span>
            <span style="color: var(--text-color, #64748B); opacity: 0.85; margin-left: 10px;">| &nbsp; <b>{len(filtered_hotels)}</b> exceptional properties found</span>
        </div>
        <div style="font-size: 0.9rem; color: var(--text-color, #475569); opacity: 0.85; font-weight: 500;">
            📅 Stay Duration: <b>{num_nights} nights</b> ({check_in.strftime('%b %d')} to {check_out.strftime('%b %d')})
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    if len(filtered_hotels) == 0:
        st.info("⚠️ No hotels matched your exact filtering constraints. Try widening your budget, distance, or removing some amenities.")
    else:
        # Render Hotels in a Beautiful 3-column Grid
        col_count = 3
        for i in range(0, len(filtered_hotels), col_count):
            row_hotels = filtered_hotels[i:i+col_count]
            cols = st.columns(col_count)
            for j, hotel in enumerate(row_hotels):
                with cols[j]:
                    # Render premium hotel card
                    st.markdown(get_hotel_card_html(hotel), unsafe_allow_html=True)
                    
                    # Custom expander for premium booking and details simulation
                    with st.expander(f"✨ View Details & Book stay", expanded=False):
                        st.markdown(f"#### {hotel['name']}")
                        st.markdown(f"**Room Standard**: Superior {hotel['bed_size']} Room")
                        st.markdown(f"**Vicinity**: {hotel['vicinity']}")
                        st.write("---")
                        
                        # Calculate total price
                        total_stay_cost = hotel['price_per_night'] * num_nights
                        tax_amt = int(total_stay_cost * 0.12)
                        grand_total = total_stay_cost + tax_amt
                        
                        col_det1, col_det2 = st.columns(2)
                        with col_det1:
                            st.write(f"🏨 Rate per night: **${hotel['price_per_night']}**")
                            st.write(f"📆 Nights: **{num_nights} nights**")
                            st.write(f"🚶 Center distance: **{hotel['distance_from_center']} km**")
                        with col_det2:
                            st.write(f"💵 Room Subtotal: **${total_stay_cost}**")
                            st.write(f"🧾 Local Taxes (12%): **${tax_amt}**")
                            st.markdown(f"### Total: **${grand_total}**")
                        
                        st.write("---")
                        if st.button("✈️ Reserve Now (Simulated)", key=f"book_{hotel['id']}"):
                            st.success(f"🎉 **Reservation Confirmed!** We've reserved the **Superior {hotel['bed_size']} Room** at **{hotel['name']}** for **{num_nights} nights** ({check_in.strftime('%B %d, %Y')} - {check_out.strftime('%B %d, %Y')}). A confirmation package has been sent to your email!")

with tab_map:
    st.markdown("### 🗺️ Custom Property Coordinates Map (Plotly Interactive Map)")
    st.write("Markers represent hotel locations relative to the city center. Hover or click markers to inspect properties.")
    
    if len(filtered_hotels) == 0:
        st.warning("No properties to map. Adjust filters to display matching coordinates.")
    else:
        # Create a DataFrame for Plotly Map
        map_df = pd.DataFrame([
            {
                "Hotel Name": h["name"],
                "Price": f"${h['price_per_night']}/night",
                "Star Rating": f"{h['star_rating']}★",
                "Distance (km)": f"{h['distance_from_center']} km",
                "Vicinity": h["vicinity"],
                "Latitude": h["latitude"],
                "Longitude": h["longitude"],
                "Price per Night ($)": h["price_per_night"]
            }
            for h in filtered_hotels
        ])
        
        # Center of the map
        avg_lat = sum(h['latitude'] for h in filtered_hotels) / len(filtered_hotels)
        avg_lon = sum(h['longitude'] for h in filtered_hotels) / len(filtered_hotels)
        
        fig = px.scatter_mapbox(
            map_df,
            lat="Latitude",
            lon="Longitude",
            hover_name="Hotel Name",
            hover_data={
                "Price": True,
                "Star Rating": True,
                "Distance (km)": True,
                "Vicinity": True,
                "Latitude": False,
                "Longitude": False
            },
            color="Price per Night ($)",
            color_continuous_scale="Viridis",
            zoom=12,
            height=600
        )
        
        fig.update_layout(
            mapbox_style="carto-positron",
            mapbox=dict(
                center=dict(lat=avg_lat, lon=avg_lon),
            ),
            margin={"r":0,"t":0,"l":0,"b":0},
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)"
        )
        
        fig.update_traces(marker=dict(size=14, opacity=0.85))
        
        st.plotly_chart(fig, use_container_width=True)

with tab_analytics:
    st.markdown("### 📊 Custom Price, Distance, & Star Rating Analytics")
    st.write("Understand the correlation between hotel pricing, proximity to center, and overall luxury rating.")
    
    if len(filtered_hotels) < 2:
        st.info("💡 Add more filters or search queries to see dynamic analytics comparing multiple hotels.")
    else:
        # Create a pandas dataframe for plotting
        chart_data = pd.DataFrame([
            {
                "Name": h["name"],
                "Price per Night ($)": h["price_per_night"],
                "Distance from Center (km)": h["distance_from_center"],
                "Star Rating": h["star_rating"]
            }
            for h in filtered_hotels
        ])
        
        col_c1, col_c2 = st.columns(2)
        with col_c1:
            st.markdown("#### 💵 Rate per Night vs. Star Rating")
            # Scatter chart
            st.scatter_chart(
                data=chart_data,
                x="Star Rating",
                y="Price per Night ($)",
                color="Name",
                height=350
            )
            
        with col_c2:
            st.markdown("#### 🏃 Rate per Night vs. Proximity to Center")
            st.scatter_chart(
                data=chart_data,
                x="Distance from Center (km)",
                y="Price per Night ($)",
                color="Name",
                height=350
            )
            
        st.write("---")
        st.markdown("#### 📋 Stays Comparison Matrix")
        # Display styled table
        st.dataframe(
            chart_data.set_index("Name"),
            use_container_width=True
        )
