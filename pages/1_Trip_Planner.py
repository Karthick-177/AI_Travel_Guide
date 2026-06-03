"""
WanderAI - AI Trip Planner Page
"""

import streamlit as st
import time
from utils.helpers import inject_custom_css, render_gradient_divider, render_sidebar
from utils.gemini_client import GeminiClient

# Page configuration
st.set_page_config(
    page_title="Trip Planner — WanderAI",
    page_icon="🗺️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Custom styling
inject_custom_css()

# ── Sidebar ─────────────────────────────────────────────────────
render_sidebar()

# Initialize Session State
if "chat_messages" not in st.session_state:
    st.session_state["chat_messages"] = []
if "saved_trips" not in st.session_state:
    st.session_state["saved_trips"] = []

# Title
st.markdown(
    """
    <h1 style="font-family: 'Outfit', sans-serif; font-weight: 800; font-size: 2.5rem; margin-bottom: 0.5rem;">
        🗺️ AI Trip Planner
    </h1>
    <p style="color: #94a3b8; font-size: 1.1rem; margin-bottom: 2rem;">
        Chat with WanderAI to create custom travel itineraries.
    </p>
    """,
    unsafe_allow_html=True,
)

# Helper mock response for demo mode
DEMO_RESPONSE = """## 🇯🇵 5-Day Tokyo Food & Culture Itinerary

Here is a personalized 5-day itinerary designed for Tokyo, Japan, focused on incredible local food, rich cultural heritage, and iconic sights.

### 📅 Day 1: Modern Icons & Neon Lights (Shibuya & Shinjuku)
* **Morning (09:00 - 12:00)**: Start at **Meiji Shrine**, a serene shinto shrine nestled inside a massive forest. Walk through the giant torii gate to clear your mind.
* **Lunch (12:30 - 13:30)**: Head to Shibuya and grab a bowl of classic Tonkotsu Ramen at **Ichiran Shibuya** (Est. Cost: $10-15).
* **Afternoon (14:00 - 17:00)**: Experience the famous **Shibuya Crossing**. Shop around Shibuya 109 and visit the Hachiko Statue.
* **Evening (18:00 - 21:00)**: Explore the narrow alleyways of **Omoide Yokocho** in Shinjuku for dinner (Yakitori skewers, grilled vegetables) and drink at tiny bars in **Golden Gai** (Est. Cost: $30-50).
* 💡 *Pro Tip*: Get a Suica card on your phone for easy train travel!

### 📅 Day 2: Historic Temples & Traditional Flavors (Asakusa & Ueno)
* **Morning (09:00 - 11:30)**: Visit Tokyo's oldest temple, **Senso-ji** in Asakusa. Walk down Nakamise Street to shop for traditional souvenirs.
* **Lunch (12:00 - 13:00)**: Try **Tempura** at **Daitsune** or grab street snacks like Melonpan and Ningyo-yaki.
* **Afternoon (13:30 - 16:30)**: Walk through **Ueno Park** and explore **Ameyoko Market**, a bustling open-air market street.
* **Evening (18:00 - 21:30)**: Enjoy a traditional **Chanko Nabe** (sumo wrestler hot pot) or Sushi in Asakusa (Est. Cost: $40-60).

*(Itinerary truncated for preview...)*
"""

# Main area
has_key = bool(st.session_state.get("api_key"))

if not has_key:
    provider = st.session_state.get("api_provider", "Google Gemini")
    st.info(f"💡 **Demo Mode Active**: You can chat with the planner! Enter a {provider} API Key in the sidebar to get real AI-generated plans. Currently using simulated mock responses.")

# Custom template suggestions
suggestions = [
    "5 days in Paris for an art & romance trip",
    "A budget-friendly weekend in Bali with beaches & nature",
    "A 7-day family trip to Rome & Florence",
    "A food tour in Kyoto for 3 days"
]

# Display suggestions if chat is empty
if len(st.session_state["chat_messages"]) == 0:
    st.markdown("### 💡 Suggestions to get started:")
    cols = st.columns(2)
    for i, sug in enumerate(suggestions):
        with cols[i % 2]:
            if st.button(sug, use_container_width=True, key=f"sug_{i}"):
                st.session_state["planner_query"] = sug

# If a query was passed from the landing page or suggestions
if "planner_query" in st.session_state:
    query = st.session_state.pop("planner_query")
    st.session_state["chat_messages"].append({"role": "user", "parts": [query]})
    
    # Process response
    if has_key:
        try:
            client = GeminiClient(
                api_key=st.session_state["api_key"],
                model_name=st.session_state.get("model_name", "gemini-2.0-flash")
            )
            response_chunks = []
            
            # Format history for API
            history = []
            for msg in st.session_state["chat_messages"][:-1]:
                history.append({
                    "role": "user" if msg["role"] == "user" else "model",
                    "parts": msg["parts"]
                })
            
            # Streaming response placeholder
            with st.spinner("AI is crafting your itinerary..."):
                response_generator = client.chat(history, query)
                full_text = ""
                for chunk in response_generator:
                    full_text += chunk
                
            st.session_state["chat_messages"].append({"role": "model", "parts": [full_text]})
        except Exception as e:
            error_msg = str(e)
            if "429" in error_msg or "quota" in error_msg.lower():
                st.error("🚨 **API Quota Exceeded (Error 429)**\n\nYour Gemini API key has exceeded its rate limits or daily quota.\n\n**How to fix:**\n1. Try switching the Gemini Model in the sidebar settings (e.g., from *Gemini 2.0 Flash* to *Gemini 1.5 Flash* or *Gemini 1.5 Pro*).\n2. Wait a moment and retry.\n3. Verify your API key has active billing or quota allocations in Google AI Studio.")
            else:
                st.error(f"Failed to connect to Gemini API: {error_msg}")
            st.session_state["chat_messages"].append({"role": "model", "parts": [f"Error: {error_msg}. Please check your API key in the sidebar."]})
    else:
        # Simulated response
        time.sleep(1.0)
        from utils.helpers import generate_mock_itinerary
        mock_resp = generate_mock_itinerary(query)
        st.session_state["chat_messages"].append({"role": "model", "parts": [mock_resp]})

# Display conversation history
for i, msg in enumerate(st.session_state["chat_messages"]):
    role = msg["role"]
    content = msg["parts"][0]
    
    with st.chat_message("user" if role == "user" else "assistant"):
        st.markdown(content)
        
        # If it's a model message, add option to save it
        if role == "model" and not content.startswith("Error"):
            # Check if this content is already saved
            already_saved = any(trip["content"] == content for trip in st.session_state["saved_trips"])
            if not already_saved:
                if st.button("💾 Save to My Trips", key=f"save_{i}"):
                    # Extract title or default
                    title = "My Trip"
                    for line in content.split("\n"):
                        if line.startswith("#"):
                            title = line.replace("#", "").strip()
                            break
                    st.session_state["saved_trips"].append({
                        "id": f"trip_{int(time.time())}",
                        "title": title,
                        "content": content,
                        "created_at": time.strftime("%Y-%m-%d %H:%M")
                    })
                    st.success("Itinerary saved to 'My Trips'! Go to the 'My Trips' page to view it.")
                    st.rerun()
            else:
                st.markdown(
                    '<span class="status-badge badge-green">✓ Saved in My Trips</span>',
                    unsafe_allow_html=True,
                )

# Chat Input
user_input = st.chat_input("Ask for modifications or a new trip plan...")
if user_input:
    st.session_state["planner_query"] = user_input
    st.rerun()

# Clear Conversation
if len(st.session_state["chat_messages"]) > 0:
    st.markdown(render_gradient_divider(), unsafe_allow_html=True)
    if st.button("🧹 Clear Chat History"):
        st.session_state["chat_messages"] = []
        st.rerun()
